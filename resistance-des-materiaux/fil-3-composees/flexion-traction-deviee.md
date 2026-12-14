---
titre: Flexion composée et flexion déviée
niveau: avance
classe: BAC+2
tags: [but-gmp, R4.02, flexion composée, flexion déviée, superposition, axe neutre, noyau central, poteau]
ordre: 1
resume: Une pièce réelle est souvent tendue ou comprimée et fléchie à la fois. Dans le domaine élastique, on additionne les contraintes : σ = N/S − Mfz y/IGz + Mfy z/IGy. L'axe neutre se décale avec N et s'incline quand la flexion est déviée ; le point le plus sollicité est un coin de la section. Exemple fil rouge : le poteau de la potence quand le bras tourne.
---

> **Fil rouge 3 (sollicitations composées)** · **Vient de** : [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md), [traction et compression](../fil-1-bases/traction-compression.md), [moments quadratiques](../fil-2-flexion/moments-quadratiques.md) · outil maths : [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md) (angle le plus défavorable) · **Sert à** : [flexion et torsion des arbres](flexion-torsion-arbres.md), [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) (qui reprennent le poteau), flambement (fil 4)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.02 « Dimensionnement des Structures » (sollicitations composées : flexion et traction ou compression, flexion déviée, superposition des contraintes, condition de résistance) ; repère : fiche F213 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Un poteau comprimé et fléchi à la fois

Revenons à la potence d'atelier. Le palan, au bout du bras de $L = 2$ m, porte $F = 4\,905$ N. Le bras est encastré en haut du poteau, qui est lui-même encastré dans le sol.

On coupe le poteau à une hauteur quelconque et on écrit le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md). Pour le poteau, l'axe $\vec{x}$ est vertical vers le haut, $\vec{y}$ horizontal vers le bras et $\vec{z} = \vec{x} \wedge \vec{y}$ complète le repère direct : sur la vue de face, $\vec{z}$ s'enfonce dans la feuille.

La partie haute (II) porte la charge $-F\,\vec{x}$ au point $B$, au bout du bras. Son moment en $G$ vaut $\overrightarrow{GB} \wedge (-F\,\vec{x}) = F\,L\,\vec{z}$. Le torseur de cohésion a donc **deux** composantes non nulles :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} -F & 0 \\ 0 & 0 \\ 0 & F\,L \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

L'effort normal $N = -F$ comprime le poteau ; le moment fléchissant $M_{fz} = F\,L$ le fait plier vers le bras. On dit que le poteau est en **flexion composée** : flexion plus traction ou compression.

![Le poteau de la potence coupé à la hauteur x : à gauche, la potence à l'échelle (poteau de 3 m, bras de L = 2 m, F = 4 905 N au bout) ; à droite, la partie basse I isolée : en G, N = −F = −4 905 N (flèche vers le bas, sens réel : compression) et M_fz = F L = 9 810 N·m (arc horaire, sens réel, positif autour de z qui s'enfonce dans la feuille) ; côté bras, fibres comprimées ; côté opposé, fibres tendues](img/fco-poteau-coupure.svg)

Sur le dessin, les deux actions sont tracées dans leur **sens réel**. L'arc tourne dans le sens horaire pour le lecteur : c'est le sens positif autour de $\vec{z}$, qui s'éloigne de lui.

::: facile
Le poteau porte le bras, et le bras porte la charge.
La charge appuie sur le poteau : il est **comprimé**.
La charge est à 2 m du poteau : elle le fait aussi **plier**.
Compression et flexion en même temps : c'est la **flexion composée**.
:::

## Additionner les contraintes : le principe de superposition

On sait déjà calculer chaque contrainte seule. La [compression](../fil-1-bases/traction-compression.md) donne $\sigma = N/S$, la même sur toute la section. La [flexion](../fil-2-flexion/contraintes-flexion.md) donne $\sigma = -M_{fz}\,y/I_{Gz}$, qui varie linéairement avec $y$.

Le **principe de superposition** dit que, sous certaines hypothèses, l'effet de plusieurs charges est la **somme** des effets de chaque charge seule. Il est valable tant que :

- le matériau reste dans son **domaine élastique** : la loi de Hooke $\sigma = E\,\varepsilon$ est linéaire ;
- les **déformations restent petites** : on écrit l'équilibre sur la forme non déformée, comme dans le cours sur les [hypothèses du modèle poutre](../fil-1-bases/hypotheses-modele-poutre.md).

Le cours sur la [déformée](../fil-2-flexion/deformee-fleche.md) a additionné des flèches ; on additionne ici des contraintes, point par point de la section.

```mermaid
flowchart TB
    A["Torseur de cohésion :<br/>N, Mfy, Mfz"] --> B["Effet de N seul :<br/>σ = N/S"]
    A --> C["Effet de Mfz seul :<br/>σ = −Mfz y/IGz"]
    A --> D["Effet de Mfy seul :<br/>σ = Mfy z/IGy"]
    B --> E["Superposition :<br/>on additionne"]
    C --> E
    D --> E
    E --> F["Point le plus sollicité :<br/>σ max ≤ Rpe"]
```

> **À retenir** : dans le domaine élastique et en petites déformations, les contraintes normales **s'additionnent** : $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$ ; on vérifie la plus grande, au point le plus éloigné de l'axe neutre.

::: facile
On sait faire la compression seule.
On sait faire la flexion seule.
Si le métal reste élastique, on peut **ajouter** les 2 effets.
C'est le **principe de superposition**.
:::

## Quand le bras tourne : la flexion déviée

Une potence d'atelier est **pivotante** : on fait tourner le bras autour du poteau pour déposer la charge où l'on veut. Le moment fléchissant reste perpendiculaire au bras : il tourne avec lui.

Quand le bras fait l'angle $\theta$ avec $\vec{y}$, le moment a deux composantes, $M_{fy}$ et $M_{fz}$ : on parle de **flexion déviée**. Le poteau plie alors dans une direction qui n'est plus portée par $\vec{y}$ ou $\vec{z}$, les axes de la section.

Pour un tube carré, la direction la plus défavorable est la **diagonale** : le coin du tube est plus loin de l'axe neutre que le milieu d'un côté. Le calcul du poteau doit donc envisager toutes les positions du bras.

::: facile
Le bras de la potence tourne autour du poteau.
Le poteau plie toujours vers le bras.
Si le bras est hors des axes du tube, la flexion est **déviée**.
Pour un tube carré, le pire est la diagonale : le coin souffre le plus.
:::

# Les formules

## La contrainte en flexion composée

On additionne la contrainte de compression ou de traction et la contrainte de flexion. En un point de la section situé à la cote $y$ de $G$ :

$$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}}$$

**Ce que cela représente.**

- **Données.** Barre rectangulaire $b = 40$ mm, $h = 120$ mm, tirée par $N = 48$ kN appliqué à $e = 25$ mm au-dessus de $G$ ; donc $S = 4\,800$ mm², $I_{Gz} = 5{,}76 \times 10^6$ mm⁴ et $M_{fz} = -N\,e = -1{,}2 \times 10^6$ N·mm.
- **Méthode.** En haut, $y = 60$ mm :

  $$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}} = \frac{48\,000}{4\,800} - \frac{(-1{,}2 \times 10^6) \times 60}{5{,}76 \times 10^6} = 10 + 12{,}5$$

- **Résultat.** $\sigma = 22{,}5$ MPa en haut et $\sigma = 10 - 12{,}5 = -2{,}5$ MPa en bas.
- **Interprétation.** La traction seule donnerait 10 MPa partout : l'excentrement de 25 mm multiplie la contrainte maximale par 2,25.

![Principe de superposition sur une barre rectangulaire 40 × 120 mm tirée par N = 48 kN appliqué à e = 25 mm au-dessus de G (M_fz = −N e = −1,2 kN·m) ; graphes exacts en fonction de y, même échelle verticale que la barre : traction seule N/S = 10 MPa uniforme, plus flexion seule de −12,5 à 12,5 MPa, égale σ de −2,5 MPa en bas (y = −60 mm) à 22,5 MPa en haut (y = 60 mm) ; l'axe neutre descend en y = −48 mm](img/fco-superposition.svg)

**Sur le schéma.**

- **Rectangle vert.** La traction seule charge toute la section de la même façon, 10 MPa.
- **Triangles violets.** La flexion seule va de $-12{,}5$ à $12{,}5$ MPa, nulle en $G$.
- **Trapèze bleu.** La somme est encore une droite, mais elle ne passe plus par $G$.
- **Interprétation.** Additionner une constante et une fonction linéaire de $y$ donne une fonction affine de $y$ : la répartition reste plane, seul le zéro se déplace.

## L'axe neutre se décale

L'**axe neutre** est la droite de la section où $\sigma = 0$ : c'est la trace des fibres neutres du cours sur les [contraintes en flexion](../fil-2-flexion/contraintes-flexion.md). En flexion simple, il passe par $G$. En flexion composée, on l'obtient en annulant $\sigma$ :

$$y_0 = \frac{N\,I_{Gz}}{S\,M_{fz}}$$

:::: calcul Position de l'axe neutre en flexion composée
- [3] On cherche la cote $y_0$ où la contrainte s'annule :

  $$\frac{N}{S} - \frac{M_{fz}\,y_0}{I_{Gz}} = 0$$

- [4] On ajoute $M_{fz}\,y_0/I_{Gz}$ aux deux membres :

  $$\frac{M_{fz}\,y_0}{I_{Gz}} = \frac{N}{S}$$

- [4] On multiplie par $I_{Gz}$ puis on divise par $M_{fz}$, supposé non nul (sinon il n'y a pas de flexion et pas d'axe neutre).
- [1] Résultat :

  $$y_0 = \frac{N\,I_{Gz}}{S\,M_{fz}}$$

::::

**Ce que cela représente.**

- **Données.** La barre précédente : $N = 48\,000$ N, $I_{Gz} = 5{,}76 \times 10^6$ mm⁴, $S = 4\,800$ mm², $M_{fz} = -1{,}2 \times 10^6$ N·mm.
- **Méthode.** On remplace :

  $$y_0 = \frac{48\,000 \times 5{,}76 \times 10^6}{4\,800 \times (-1{,}2 \times 10^6)}$$

- **Résultat.** $y_0 = -48$ mm : l'axe neutre est descendu de 48 mm, il reste dans la section ($|y_0| < 60$ mm).
- **Interprétation.** Plus $N$ est grand devant $M_{fz}$, plus l'axe neutre s'éloigne de $G$ ; s'il sort de la section, toute la section travaille dans le même sens.

## La condition de résistance en flexion composée

La contrainte est une fonction affine de $y$ : elle est extrême sur les fibres les plus éloignées, $y = \pm v$. La plus grande valeur absolue vaut, avec $W_{el} = I_{Gz}/v$ :

$$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el}} \leq R_{pe}$$

:::: calcul Plus grande contrainte en flexion composée
- [3] La fonction $y \mapsto \sigma(y) = N/S - M_{fz}\,y/I_{Gz}$ est affine : sur l'intervalle $[-v\,;\,v]$, sa valeur absolue est la plus grande à l'une des deux bornes.
- [4] On remplace $y = \pm v$ et l'on reconnaît $I_{Gz}/v = W_{el}$ :

  $$\sigma(\pm v) = \frac{N}{S} \mp \frac{M_{fz}}{W_{el}}$$

- [4] L'inégalité triangulaire, $|a + b| \leq |a| + |b|$, donne pour chacune des deux fibres :

  $$\left|\frac{N}{S} \mp \frac{M_{fz}}{W_{el}}\right| \leq \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el}}$$

- [3] L'égalité a lieu sur la fibre où les deux termes ont le même signe : cette fibre existe toujours, car on peut choisir le signe $\mp$.
- [1] Résultat :

  $$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el}}$$

::::

**Ce que cela représente.**

- **Données.** Barre précédente : $|N|/S = 10$ MPa ; $W_{el} = I_{Gz}/v = 5{,}76 \times 10^6/60 = 96\,000$ mm³ ; acier S235 avec $s = 3$, soit $R_{pe} = 235/3 \approx 78{,}3$ MPa.
- **Méthode.** $\sigma_{\max} = |N|/S + |M_{fz}|/W_{el} = 10 + 1{,}2 \times 10^6/96\,000 = 10 + 12{,}5$.
- **Résultat.** $\sigma_{\max} = 22{,}5$ MPa $\leq 78{,}3$ MPa : la barre résiste.
- **Interprétation.** Aux deux bords, $\sigma = N/S \pm |M_{fz}|/W_{el}$ ; la fibre où les deux termes ont le même signe est la plus chargée.

Le coefficient $s = 3$ est un choix pédagogique pour un appareil de levage, le même que dans tout le fil rouge. Pour une pièce **comprimée et élancée**, comme un poteau, la condition de résistance ne suffit pas : il faut aussi vérifier le flambement (fil 4).

## Approfondissement : le noyau central

Une charge de compression posée sur un pilier en maçonnerie ne doit créer **aucune traction**, car la maçonnerie ne la supporte pas. On cherche donc la zone où l'on peut appliquer l'effort normal sans que la contrainte change de signe : c'est le **noyau central** de la section.

Pour un effort $N$ appliqué sur l'axe $\vec{y}$, à la distance $e$ de $G$, la contrainte garde le même signe partout si :

$$e \leq \frac{W_{el}}{S}$$

:::: calcul Limite du noyau central sur un axe
- [3] L'effort $N$ appliqué en $(e\,;\,0)$ donne $M_{fz} = -N\,e$, donc en tout point :

  $$\sigma = \frac{N}{S} + \frac{N\,e\,y}{I_{Gz}}$$

- [4] Pour $N > 0$ et $e > 0$, le terme de flexion est le plus négatif sur la fibre opposée, $y = -v$.
- [3] On écrit que la contrainte y reste positive :

  $$\frac{N}{S} - \frac{N\,e\,v}{I_{Gz}} \geq 0$$

- [4] On divise par $N > 0$ : le sens de l'inégalité ne change pas ; puis on isole $e$ en multipliant par $I_{Gz}/v > 0$, et l'on reconnaît $W_{el} = I_{Gz}/v$.
- [3] Pour un rectangle, $W_{el} = b\,h^2/6$ et $S = b\,h$, d'où $W_{el}/S = h/6$.
- [1] Résultat :

  $$e \leq \frac{W_{el}}{S} \qquad \text{rectangle :} \quad e \leq \frac{h}{6}$$

::::

Sur l'axe $\vec{z}$, le même calcul donne $e \leq b/6$. On admet qu'entre ces quatre sommets, la limite du noyau d'un rectangle est faite de segments : le noyau est un losange.

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm ; poteau en tube 150 × 150 × 8, $S = 4\,480$ mm², $W_{el} = I_{Gz}/v = 1\,490 \times 10^4/75$ mm³.
- **Méthode.** Rectangle : $e_y = h/6 = 120/6$ et $e_z = b/6 = 40/6$. Tube : $W_{el}/S = 198\,667/4\,480$.
- **Résultat.** Noyau du rectangle : losange de demi-diagonales 20 mm et 6,7 mm. Tube : $W_{el}/S \approx 44{,}4$ mm.
- **Interprétation.** La charge à 25 mm sort du noyau : une petite zone est comprimée ($-2{,}5$ MPa). Le poteau porte la charge à 2 000 mm de $G$ : il est loin de son noyau.

![Noyau central de la section rectangulaire 40 × 120 mm, vue suivant x : losange orange de sommets y = ±h/6 = ±20 mm et z = ±b/6 ≈ ±6,7 mm ; le point P, à e = 25 mm de G, est hors du noyau ; pour le tube 150 × 150 × 8 du poteau, W/S ≈ 44,4 mm alors que le bras porte la charge à 2 000 mm de G](img/fco-noyau.svg)

## La flexion déviée : deux moments fléchissants

Quand le moment fléchissant n'est porté ni par $\vec{y}$ ni par $\vec{z}$, on le décompose sur $\vec{y}$ et $\vec{z}$ : $M_{fy}$ et $M_{fz}$. Avec $\vec{y}$ et $\vec{z}$ axes de symétrie de la section (rectangle, tube, IPE), la superposition donne :

$$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}} + \frac{M_{fy}\,z}{I_{Gy}}$$

Attention aux signes : le terme en $M_{fz}$ porte un signe **moins**, le terme en $M_{fy}$ un signe **plus**. Cela vient du produit vectoriel, comme le montre la démonstration ci-dessous.

::: demonstration

**Données.** Section droite de centre de gravité $G$, dont $\vec{y}$ et $\vec{z}$ sont des axes de symétrie ; torseur de cohésion réduit à $N$, $M_{fy}$, $M_{fz}$ ; domaine élastique et petites déformations.

**On cherche.** La contrainte normale $\sigma(y, z)$ en tout point de la section.

**Raisonnement.** Démonstration directe : on calcule le moment des petites forces $\sigma\,dS\,\vec{x}$, puis on vérifie qu'une contrainte affine en $y$ et $z$ redonne exactement $N$, $M_{fy}$ et $M_{fz}$.

:::: calcul Contrainte normale en flexion déviée composée
- [3] Le point $P$ de coordonnées $(0\,;\,y\,;\,z)$ porte la force $\sigma\,dS\,\vec{x}$. Son moment en $G$ est :

  $$\overrightarrow{GP} \wedge \sigma\,dS\,\vec{x} = (y\,\vec{y} + z\,\vec{z}) \wedge \sigma\,dS\,\vec{x}$$

- [4] La base est directe : $\vec{y} \wedge \vec{x} = -\vec{z}$ et $\vec{z} \wedge \vec{x} = \vec{y}$.
- [3] On somme sur la section : la composante sur $\vec{z}$ donne $M_{fz}$, celle sur $\vec{y}$ donne $M_{fy}$ :

  $$M_{fz} = -\int_S y\,\sigma\,dS \qquad M_{fy} = \int_S z\,\sigma\,dS$$

- [3] Les sections restent planes (hypothèse de Navier-Bernoulli, vue avec le [modèle poutre](../fil-1-bases/hypotheses-modele-poutre.md)) et le matériau suit la loi de Hooke : $\sigma$ est une fonction affine de $y$ et $z$, que l'on écrit $\sigma = a + b\,y + c\,z$.
- [4] $G$ est le centre de gravité : $\int_S y\,dS = \int_S z\,dS = 0$. Les axes sont de symétrie : les points $(y\,;\,z)$ et $(y\,;\,-z)$ donnent des produits $y\,z$ opposés, donc $\int_S y\,z\,dS = 0$.
- [3] Résultante : $N = \int_S \sigma\,dS = a\,S$, donc $a = N/S$.
- [4] Moment sur $\vec{z}$ : $M_{fz} = -\int_S (a\,y + b\,y^2 + c\,y\,z)\,dS = -b\,I_{Gz}$, par linéarité de l'intégrale.
- [4] Moment sur $\vec{y}$ : $M_{fy} = \int_S (a\,z + b\,y\,z + c\,z^2)\,dS = c\,I_{Gy}$.
- [2] D'où les trois coefficients :

  $$a = \frac{N}{S} \qquad b = -\frac{M_{fz}}{I_{Gz}} \qquad c = \frac{M_{fy}}{I_{Gy}}$$

- [1] Résultat :

  $$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}} + \frac{M_{fy}\,z}{I_{Gy}}$$

::::

**Conclusion.** $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$, en MPa, avec $N$ en N, $S$ en mm², les moments en N·mm, $y$ et $z$ en mm, $I_{Gy}$ et $I_{Gz}$ en mm⁴.

:::

**Ce que cela représente.**

- **Données.** Poteau en tube 150 × 150 × 8 ($S = 4\,480$ mm², $I_{Gy} = I_{Gz} = 1\,490$ cm⁴), bras tourné de $\theta = 30°$ : $M_{fz} = F\,L\cos\theta \approx 8\,496$ N·m et $M_{fy} = -F\,L\sin\theta = -4\,905$ N·m.
- **Méthode.** Au coin côté bras, $y = z = 75$ mm, on remplace dans $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$ :

  $$\sigma = -\frac{4\,905}{4\,480} - \frac{8\,496\,000 \times 75}{1\,490 \times 10^4} + \frac{-4\,905\,000 \times 75}{1\,490 \times 10^4}$$

- **Résultat.** $\sigma \approx -1{,}09 - 42{,}76 - 24{,}69 \approx -68{,}5$ MPa : c'est le coin le plus comprimé.
- **Interprétation.** Les deux flexions comprimant ce coin, leurs effets s'ajoutent ; dans la flexion droite ($\theta = 0$), on n'aurait que $-1{,}1 - 49{,}4 = -50{,}5$ MPa.

![Flexion déviée du poteau, tube 150 × 150 × 8, bras tourné de θ = 30°, vue de dessus (y vers la droite, z vers le haut, x vers le lecteur) : le vecteur moment M est perpendiculaire au bras, de composantes M_fz = F L cos θ = 8 496 N·m et M_fy = −F L sin θ = −4 905 N·m ; l'axe neutre (vert) est perpendiculaire au bras, à 1,66 mm de G du côté opposé ; contraintes aux coins : −68,5 MPa au coin côté bras, 66,4 MPa au coin opposé, −19,2 et 17,0 MPa aux deux autres](img/fco-deviee.svg)

**Sur le schéma.**

- **Flèche orange.** La direction du bras, à $\theta = 30°$ de $\vec{y}$.
- **Vecteur violet.** Le moment, perpendiculaire au bras, et ses deux composantes sur $\vec{z}$ et sur $-\vec{y}$.
- **Coins.** $-68{,}5$ MPa côté bras, $66{,}4$ MPa à l'opposé, $-19{,}2$ et $17{,}0$ MPa sur l'autre diagonale.
- **Interprétation.** Pour un tube carré, $I_{Gy} = I_{Gz}$ : l'axe neutre est perpendiculaire au bras, décalé de 1,66 mm par la compression.

## L'axe neutre incliné

Sans effort normal, l'axe neutre passe par $G$. On note $\alpha$ l'angle du vecteur moment avec $\vec{z}$ et $\beta$ celui de l'axe neutre avec $\vec{z}$ ; on trouve :

$$\tan\beta = \frac{I_{Gz}}{I_{Gy}}\,\tan\alpha \qquad \text{avec} \qquad \tan\alpha = \frac{M_{fy}}{M_{fz}}$$

:::: calcul Inclinaison de l'axe neutre
- [3] Avec $N = 0$, l'axe neutre est l'ensemble des points où :

  $$-\frac{M_{fz}\,y}{I_{Gz}} + \frac{M_{fy}\,z}{I_{Gy}} = 0$$

- [4] On ajoute $M_{fz}\,y/I_{Gz}$ aux deux membres, puis on multiplie par $I_{Gz}/M_{fz}$, avec $M_{fz} \neq 0$ :

  $$y = \frac{M_{fy}\,I_{Gz}}{M_{fz}\,I_{Gy}}\,z$$

- [3] C'est une droite qui passe par $G$, de coefficient directeur $\tan\beta$ dans le repère $(G, \vec{z}, \vec{y})$.
- [4] Le vecteur moment $M_{fy}\,\vec{y} + M_{fz}\,\vec{z}$ a, dans le même repère, le coefficient directeur $\tan\alpha = M_{fy}/M_{fz}$.
- [1] Résultat :

  $$\tan\beta = \frac{I_{Gz}}{I_{Gy}}\,\tan\alpha$$

::::

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm : $I_{Gz} = 5{,}76 \times 10^6$ mm⁴, $I_{Gy} = 120 \times 40^3/12 = 0{,}64 \times 10^6$ mm⁴ ; $M_{fz} = -1{,}2$ kN·m, $M_{fy} = -0{,}2$ kN·m.
- **Méthode.** $\tan\alpha = M_{fy}/M_{fz} = -0{,}2/(-1{,}2) = 1/6 \approx 0{,}167$, puis $\tan\beta = (I_{Gz}/I_{Gy})\tan\alpha = 9 \times 1/6 = 1{,}5$.
- **Résultat.** $\alpha \approx 9{,}5°$ mais $\beta \approx 56{,}3°$.
- **Interprétation.** Si $I_{Gy} \neq I_{Gz}$, l'axe neutre n'est plus parallèle au vecteur moment : il tourne vers l'axe de plus faible moment quadratique, ici $\vec{y}$.

Avec un effort normal, l'axe neutre garde la même inclinaison $\beta$ mais ne passe plus par $G$ : il est décalé, comme en flexion composée.

![Axe neutre incliné dans une section rectangulaire 40 × 120 mm, vue suivant x (z vers la droite, y vers le haut, x s'enfonce dans la feuille), N = 0, M_fz = −1,2 kN·m et M_fy = −0,2 kN·m : le vecteur moment M fait α = 9,5° avec z, l'axe neutre fait β = 56,3° avec z car I_Gz = 9 I_Gy ; contraintes aux coins : 18,75 MPa (haut gauche), 6,25 MPa (haut droite), −6,25 MPa (bas gauche), −18,75 MPa (bas droite)](img/fco-axe-incline.svg)

## Le point le plus sollicité

La contrainte est une fonction affine de $y$ et de $z$ : sur une section qui remplit les coins de son rectangle enveloppe (rectangle, tube, IPE ou HEA), elle est extrême en un **coin**. En posant $W_{el,z} = I_{Gz}/v_y$ et $W_{el,y} = I_{Gy}/v_z$ :

$$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el,z}} + \frac{|M_{fy}|}{W_{el,y}} \leq R_{pe}$$

:::: calcul Plus grande contrainte en flexion déviée
- [3] Tout point de la section vérifie $|y| \leq v_y$ et $|z| \leq v_z$, où $v_y$ et $v_z$ sont les demi-dimensions du rectangle enveloppe.
- [4] L'inégalité triangulaire, $|a + b + c| \leq |a| + |b| + |c|$, appliquée aux trois termes, donne :

  $$|\sigma| \leq \frac{|N|}{S} + \frac{|M_{fz}|\,|y|}{I_{Gz}} + \frac{|M_{fy}|\,|z|}{I_{Gy}}$$

- [4] On majore $|y|$ par $v_y$ et $|z|$ par $v_z$, puis on reconnaît $W_{el,z} = I_{Gz}/v_y$ et $W_{el,y} = I_{Gy}/v_z$.
- [3] L'égalité a lieu au coin $(\pm v_y\,;\,\pm v_z)$ où les trois termes ont le même signe : il appartient à la section, qui remplit les coins de son rectangle enveloppe.
- [1] Résultat :

  $$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el,z}} + \frac{|M_{fy}|}{W_{el,y}}$$

::::

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm : $W_{el,z} = 96\,000$ mm³, $W_{el,y} = 0{,}64 \times 10^6/20 = 32\,000$ mm³ ; $N = 0$, $|M_{fz}| = 1{,}2 \times 10^6$ N·mm, $|M_{fy}| = 0{,}2 \times 10^6$ N·mm.
- **Méthode.** $\sigma_{\max} = |M_{fz}|/W_{el,z} + |M_{fy}|/W_{el,y} = 1{,}2 \times 10^6/96\,000 + 0{,}2 \times 10^6/32\,000 = 12{,}5 + 6{,}25$.
- **Résultat.** $\sigma_{\max} = 18{,}75$ MPa, au coin haut gauche ($y = 60$ mm, $z = -20$ mm).
- **Interprétation.** Le petit moment $M_{fy}$, six fois plus faible que $M_{fz}$, ajoute 50 % : il agit sur l'axe faible.

Pour trouver le coin, on regarde le signe de chaque terme : le coin le plus tendu est celui où les trois termes sont positifs, le plus comprimé celui où ils sont tous négatifs.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $N$ | effort normal, positif en traction (N) | $-4\,905$ N dans le poteau de la potence |
| $M_{fz}$, $M_{fy}$ | moments fléchissants autour de $\vec{z}$ et de $\vec{y}$ (N·mm) | $F\,L\cos\theta$ et $-F\,L\sin\theta$ au pied du poteau |
| $S$ | aire de la section (mm²) | 4 480 mm² pour le tube 150 × 150 × 8 |
| $I_{Gz}$, $I_{Gy}$ | moments quadratiques autour de $(G, \vec{z})$ et $(G, \vec{y})$ (mm⁴) | 1 317 et 101 cm⁴ pour l'IPE 180 |
| $W_{el,z}$, $W_{el,y}$ | modules de flexion $I_{Gz}/v_y$ et $I_{Gy}/v_z$ (mm³) | 146,3 et 22,2 cm³ pour l'IPE 180 |
| $y_0$ | position de l'axe neutre en flexion composée (mm) | $-1{,}44$ mm pour le poteau en tube 140 × 140 × 8 |
| $\alpha$, $\beta$ | angles du vecteur moment et de l'axe neutre avec $\vec{z}$ | 2,9° et 33,1° pour le bras poussé de l'exercice 2 |
| $\theta$ | angle du bras de la potence avec $\vec{y}$ | 45° : position la plus défavorable pour un tube carré |
| $R_{pe}$ | résistance pratique, $R_e/s$ (MPa) | 78,3 MPa, S235 avec $s = 3$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Traction et compression :<br/>σ = N/S"] --> T["Flexion composée<br/>et flexion déviée"]
    B["Contraintes en flexion :<br/>σ = −Mfz y/IGz"] --> T
    C["Moments quadratiques :<br/>IGy, IGz"] --> T
    T --> D["Flexion et torsion<br/>des arbres"]
    T --> C2["Critères de Tresca<br/>et de von Mises"]
    T --> E["Flambement<br/>(fil 4)"]
```

Ce cours assemble trois outils déjà vus :

- la [traction et la compression](../fil-1-bases/traction-compression.md) donnent la contrainte uniforme $N/S$ ;
- les [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md) donnent $-M_{fz}\,y/I_{Gz}$ et le module de flexion ;
- les [moments quadratiques](../fil-2-flexion/moments-quadratiques.md) donnent $I_{Gz}$ et $I_{Gy}$, dont le rapport incline l'axe neutre.

Le cours suivant, [flexion et torsion des arbres](flexion-torsion-arbres.md), ajoute à la contrainte normale de flexion une contrainte tangentielle de torsion : on ne peut plus les additionner, il faut un critère.

Le cours des [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) reprend le poteau retenu ici, le tube 150 × 150 × 8. Le poteau comprimé, enfin, se vérifie au flambement (fil 4).

# Exemple travaillé

**Le bras de la potence est dans l'axe $\vec{y}$ ($\theta = 0$) et porte la charge maximale, $F = 4\,905$ N à $L = 2$ m. On choisit le poteau dans la série des tubes carrés finis à chaud de 8 mm d'épaisseur (NF EN 10210-2), en acier S235, avec $s = 3$.**

Les caractéristiques des tubes viennent du catalogue Tata Steel (Blue Book, tubes carrés EN 10210), recoupé avec celui de Murray Steel Products : 120 × 120 × 8, $W_{el} = 121$ cm³ ; 140 × 140 × 8, $S = 41{,}6$ cm², $I = 1\,200$ cm⁴, $W_{el} = 171$ cm³ ; 150 × 150 × 8, $S = 44{,}8$ cm², $I = 1\,490$ cm⁴, $W_{el} = 199$ cm³.

**Étape 1, le torseur de cohésion.** Dans toute section du poteau, la partie haute porte la seule charge $-F\,\vec{x}$, à la distance horizontale $L$ de $G$. On a vu que :

$$N = -F = -4\,905 \text{ N} \qquad M_{fz} = F\,L = 4\,905 \times 2\,000 = 9{,}81 \times 10^6 \text{ N·mm}$$

La charge est parallèle à $\vec{x}$ : il n'y a **pas d'effort tranchant**, et $N$ et $M_{fz}$ sont les mêmes à toutes les hauteurs. Le pied, encastré et soudé, est la section à vérifier.

**Étape 2, un premier choix en flexion seule.** La compression est faible ; on choisit d'abord le tube par la flexion, avec $R_{pe} = 235/3 \approx 78{,}33$ MPa.

:::: calcul Module de flexion minimal du poteau
- [3] En flexion seule, la condition de résistance s'écrit :

  $$\frac{|M_{fz}|}{W_{el}} \leq R_{pe}$$

- [4] On multiplie les deux membres par $W_{el} > 0$, puis on les divise par $R_{pe} > 0$ : le sens de l'inégalité ne change pas.
- [2] Application numérique :

  $$W_{el} \geq \frac{|M_{fz}|}{R_{pe}} = \frac{9{,}81 \times 10^6}{78{,}33}$$

- [1] Résultat : $W_{el} \geq 125\,234$ mm³, soit 125,2 cm³.

::::

Le tube 120 × 120 × 8 ($W_{el} = 121$ cm³) ne suffit pas ; le tube **140 × 140 × 8** ($W_{el} = 171$ cm³) convient.

**Étape 3, la vérification en flexion composée.** On reprend $\sigma = N/S - M_{fz}\,y/I_{Gz}$ avec $S = 4\,160$ mm², $I_{Gz} = 1\,200 \times 10^4$ mm⁴ et $v = 70$ mm. La compression seule donne :

$$\frac{N}{S} = \frac{-4\,905}{4\,160} \approx -1{,}18 \text{ MPa}$$

La flexion seule donne, sur les fibres extrêmes :

$$\frac{M_{fz}\,v}{I_{Gz}} = \frac{9{,}81 \times 10^6 \times 70}{1\,200 \times 10^4} \approx 57{,}23 \text{ MPa}$$

Côté bras ($y = 70$ mm), les deux compressions s'ajoutent : $\sigma = -1{,}18 - 57{,}23 \approx -58{,}4$ MPa. Côté opposé ($y = -70$ mm) : $\sigma = -1{,}18 + 57{,}23 \approx 56{,}0$ MPa. Et $58{,}4 \leq 78{,}3$ MPa : **la condition de résistance est vérifiée**.

**Étape 4, l'axe neutre.** On applique $y_0 = N\,I_{Gz}/(S\,M_{fz})$ :

$$y_0 = \frac{-4\,905 \times 1\,200 \times 10^4}{4\,160 \times 9{,}81 \times 10^6} \approx -1{,}44 \text{ mm}$$

L'axe neutre est décalé de 1,44 mm, du côté opposé au bras : la compression est trop faible pour le déplacer beaucoup.

**Étape 5, le poids propre.** Le poteau pèse 32,6 kg/m d'après le catalogue, soit environ 960 N sur 3 m : $|N|/S$ passerait de 1,18 à 1,41 MPa. Le bras et le palan ajoutent quelques pour cent au moment. On les néglige ici, comme dans le fil 2, en gardant de la marge.

![Exemple travaillé, poteau en tube carré 140 × 140 × 8, bras dans l'axe y (θ = 0) ; en haut, la section vue de dessus (y vers la droite, vers le bras) ; en bas, graphe exact de σ = −F/S − F L y / I_Gz en fonction de y, à la même échelle sur y que la section : σ = −58,4 MPa côté bras (y = 70 mm), 56,0 MPa côté opposé (y = −70 mm) ; l'axe neutre est en y = −1,44 mm ; tirets rouges : ±Rpe = ±78,3 MPa](img/fco-section-ex.svg)

**Sur le graphe.**

- **Section bleue.** Le tube est dessiné à la même échelle que l'axe des $y$ du graphe : chaque fibre est au-dessus de sa contrainte.
- **Droite bleue.** La contrainte décroît de 56,0 MPa (traction) à $-58{,}4$ MPa (compression, côté bras).
- **Point vert.** L'axe neutre, en $y = -1{,}44$ mm, presque en $G$.
- **Interprétation.** La compression ne pèse que 2 % de la contrainte maximale ; c'est la flexion qui dimensionne le poteau, et le tube 140 travaille à 75 % de $R_{pe}$.

**Décision provisoire : le tube 140 × 140 × 8 convient quand le bras est dans l'axe $\vec{y}$. Mais le bras tourne : l'exercice 3 vérifie toutes ses positions.**

# Pièges classiques

> **Piège classique** : oublier les signes. On écrit $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$ avec $N$, $M_{fy}$, $M_{fz}$ **algébriques** tirés du torseur de cohésion, puis on calcule chaque coin. Additionner des valeurs absolues sans réfléchir donne le bon maximum, mais peut placer la traction du mauvais côté de la section.

> **Piège n°2** : croire que l'axe neutre passe toujours par $G$. Avec un effort normal, il se décale de $y_0 = N\,I_{Gz}/(S\,M_{fz})$ ; en flexion déviée d'une section dont $I_{Gy} \neq I_{Gz}$, il n'est pas parallèle au vecteur moment. On le calcule, on ne le devine pas.

> **Piège n°3** : vérifier une seule position de la charge. Un bras qui tourne, une charge qui se balance ou un opérateur qui pousse créent une flexion déviée. Pour un tube carré, la diagonale ($\theta = 45°$) multiplie la contrainte de flexion par $\sqrt{2} \approx 1{,}41$ ; pour un IPE, quelques pour cent d'effort latéral suffisent à charger l'axe faible.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le bâti en C d'une presse d'atelier

Une presse d'atelier a un bâti en C, en acier S235, avec $s = 3$. Le coulisseau serre la pièce avec $F = 30$ kN, dans l'axe de la presse. La colonne du bâti a une section rectangulaire $b = 40$ mm (suivant $\vec{z}$), $h = 120$ mm (suivant $\vec{y}$) ; l'axe de la presse est à $e = 200$ mm de son centre de gravité $G$.

On prend $\vec{x}$ vertical vers le haut le long de la colonne et $\vec{y}$ horizontal, de $G$ vers l'axe de la presse.

1. Écrire le torseur de cohésion dans la section A-A de la colonne.
2. Calculer les contraintes extrêmes et vérifier la colonne.
3. Où est l'axe neutre ? Quelle part de la contrainte maximale vient de l'effort normal ?
4. Quel effort de serrage maximal la colonne supporte-t-elle ?

**Solution**

1. **Torseur.** La partie haute reçoit $+F\,\vec{x}$ dans l'axe de la presse : $N = F = 30$ kN (traction) et $M_{fz} = -F\,e = -6$ kN·m.
2. **Contraintes.** $\sigma = 6{,}25 \pm 62{,}5$ : 68,75 MPa côté presse, $-56{,}25$ MPa côté dos ; $68{,}75 \leq 78{,}3$ MPa, la colonne résiste.
3. **Axe neutre.** $y_0 = -6$ mm, côté dos ; l'effort normal apporte $6{,}25/68{,}75 \approx 9$ % de la contrainte maximale.
4. **Effort maximal.** $F_{\max} \approx 34{,}2$ kN.

::: demonstration

**Données.** $F = 30\,000$ N ; $e = 200$ mm ; section $40 \times 120$ mm, donc $S = 4\,800$ mm², $I_{Gz} = 40 \times 120^3/12 = 5{,}76 \times 10^6$ mm⁴, $v = 60$ mm, $W_{el} = 96\,000$ mm³ ; $R_{pe} = 235/3 \approx 78{,}33$ MPa.

**On cherche.** $N$ et $M_{fz}$ en A-A, $\sigma_{\max}$, $y_0$ et $F_{\max}$.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne $N$ et $M_{fz}$, la superposition donne la contrainte, puis on isole $F$ dans la condition de résistance.

:::: calcul Colonne du bâti en C
- [3] La partie haute du bâti (II) reçoit, par le coulisseau, l'action de la pièce : $+F\,\vec{x}$ au point $P$ de l'axe de la presse, avec $\overrightarrow{GP} = a\,\vec{x} + e\,\vec{y}$, où $a$ est la hauteur de $P$ au-dessus de la coupure.
- [4] Moment en $G$ : $\overrightarrow{GP} \wedge F\,\vec{x} = e\,F\,(\vec{y} \wedge \vec{x}) = -e\,F\,\vec{z}$, car $\vec{x} \wedge \vec{x} = \vec{0}$.
- [2] Donc $N = F = 30\,000$ N (traction) et $M_{fz} = -F\,e = -6 \times 10^6$ N·mm.
- [3] La contrainte s'écrit, en remplaçant $M_{fz}$ :

  $$\sigma = \frac{F}{S} + \frac{F\,e\,y}{I_{Gz}}$$

- [4] Aux bords, $y = \pm 60$ mm : $F/S = 30\,000/4\,800 = 6{,}25$ MPa et $F\,e\,v/I_{Gz} = 6 \times 10^6 \times 60/(5{,}76 \times 10^6) = 62{,}5$ MPa.
- [2] Côté presse, $\sigma = 6{,}25 + 62{,}5 = 68{,}75$ MPa ; côté dos, $\sigma = 6{,}25 - 62{,}5 = -56{,}25$ MPa.
- [3] Axe neutre, par la formule du cours :

  $$y_0 = \frac{N\,I_{Gz}}{S\,M_{fz}} = \frac{30\,000 \times 5{,}76 \times 10^6}{4\,800 \times (-6 \times 10^6)} = -6 \text{ mm}$$

- [3] Effort maximal : $\sigma_{\max} = F\,(1/S + e/W_{el}) \leq R_{pe}$ ; on divise par la parenthèse, positive :

  $$F \leq \frac{R_{pe}}{1/S + e/W_{el}}$$

- [4] Application numérique : $1/4\,800 + 200/96\,000 \approx 2{,}083 \times 10^{-4} + 2{,}083 \times 10^{-3} \approx 2{,}292 \times 10^{-3}$ mm⁻², et $78{,}33/(2{,}292 \times 10^{-3}) \approx 34\,182$ N.
- [1] Résultat :

  $$\sigma_{\max} = 68{,}75 \text{ MPa} \qquad y_0 = -6 \text{ mm} \qquad F_{\max} \approx 34{,}2 \text{ kN}$$

::::

**Conclusion.** La colonne est en traction ($N = 30$ kN) et en flexion ($M_{fz} = -6$ kN·m) ; $\sigma_{\max} = 68{,}75$ MPa côté presse, sous $R_{pe} \approx 78{,}3$ MPa ; l'axe neutre est à 6 mm de $G$ côté dos ; l'effort normal fait 9 % de la contrainte ; la presse peut serrer jusqu'à 34,2 kN.

:::

```python run
FORCE = 30000.0          # N, effort de serrage
ECCENTRICITY = 200.0     # mm, de G à l'axe de la presse
WIDTH, HEIGHT = 40.0, 120.0   # mm
RPE = 235 / 3            # MPa, S235 avec s = 3

area = WIDTH * HEIGHT                       # mm2
inertia_z = WIDTH * HEIGHT ** 3 / 12        # mm4
modulus = inertia_z / (HEIGHT / 2)          # mm3
normal_force = FORCE                        # N, traction
bending_z = -FORCE * ECCENTRICITY           # N.mm
sigma_normal = normal_force / area
sigma_bending = abs(bending_z) / modulus
sigma_press_side = sigma_normal + sigma_bending
sigma_back_side = sigma_normal - sigma_bending
y_neutral = normal_force * inertia_z / (area * bending_z)
force_max = RPE / (1 / area + ECCENTRICITY / modulus)
print(f"N/S = {sigma_normal:.2f} MPa, flexion = {sigma_bending:.2f} MPa")
print(f"côté presse : {sigma_press_side:.2f} MPa")
print(f"côté dos : {sigma_back_side:.2f} MPa")
print(f"axe neutre y0 = {y_neutral:.1f} mm")
print(f"part de N : {100 * sigma_normal / sigma_press_side:.0f} %")
print(f"F max = {force_max / 1000:.1f} kN")
```

![Exercice 1, bâti en C d'une presse d'atelier : à gauche, le bâti (schéma), le coulisseau et la pièce dans l'axe situé à e = 200 mm du centre de gravité G de la colonne, les deux efforts F = 30 kN ouvrent le C ; coupure A-A de la colonne ; à droite, graphe exact de σ = F/S + F e y / I_Gz sur la section 40 × 120 mm, y vers l'axe de la presse : 68,75 MPa côté presse (y = 60 mm), −56,25 MPa côté dos (y = −60 mm), axe neutre en y = −6 mm ; tirets rouges : Rpe = 78,3 MPa](img/fco-ex1-presse.svg)

**Sur le graphe.**

- **Schéma du bâti.** Les deux efforts $F$, sur le coulisseau et sur la table, tendent à ouvrir le C : la colonne est tendue et fléchie.
- **Droite bleue.** De $-56{,}25$ MPa au dos à 68,75 MPa côté presse : la fibre intérieure du C est la plus tendue.
- **Point vert.** L'axe neutre, 6 mm derrière $G$.
- **Interprétation.** La colonne travaille à 88 % de $R_{pe}$ ; c'est le bras de levier $e$ qui fait l'essentiel de la contrainte.

## Exercice 2 — Le bras poussé à la main

Pour faire tourner le bras de la potence, l'opérateur pousse la charge : on modélise sa poussée par un effort horizontal $H = 5$ % de $F$, soit $H \approx 245$ N, au bout du bras, suivant $\vec{z}$.

Le bras est un IPE 180 de $L = 2$ m encastré en $A$, avec $\vec{x}$ le long du bras, $\vec{y}$ vers le haut et $\vec{z}$ vers le lecteur. Catalogue Stad : $h = 180$ mm, $b = 91$ mm, $I_{Gz} = 1\,317$ cm⁴, $I_{Gy} = 101$ cm⁴. Acier S235, $s = 3$.

1. Écrire $M_{fz}$ et $M_{fy}$ à l'encastrement.
2. Calculer la contrainte aux quatre bouts des semelles. Le bras résiste-t-il ?
3. Calculer l'inclinaison de l'axe neutre et la comparer à celle de la charge.
4. Quel effort latéral maximal le bras supporte-t-il ?

**Solution**

1. **Moments.** $M_{fz} = -F\,L = -9\,810$ N·m et $M_{fy} = -H\,L \approx -490{,}5$ N·m.
2. **Contraintes.** $\sigma = \pm 67{,}0 \pm 22{,}1$ MPa : 89,1 MPa au coin le plus tendu, $> 78{,}3$ MPa : **le bras ne résiste pas** à cette poussée.
3. **Axe neutre.** La charge s'incline de 2,9° seulement, mais l'axe neutre de $\beta \approx 33{,}1°$.
4. **Effort maximal.** $H_{\max} \approx 125$ N, environ 2,6 % de $F$.

::: demonstration

**Données.** $F = 4\,905$ N, $H = 0{,}05\,F = 245{,}25$ N, $L = 2\,000$ mm ; $I_{Gz} = 1\,317 \times 10^4$ mm⁴, $v_y = 90$ mm ; $I_{Gy} = 101 \times 10^4$ mm⁴, $v_z = 45{,}5$ mm ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** $M_{fz}$, $M_{fy}$, $\sigma_{\max}$, $\beta$ et $H_{\max}$.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne les deux moments, la formule de la flexion déviée donne les contraintes aux coins, puis on isole $H$ dans la condition de résistance.

:::: calcul Bras IPE 180 en flexion déviée
- [3] À l'encastrement, la partie II est tout le bras ; elle reçoit $-F\,\vec{y} + H\,\vec{z}$ en $B$, avec $\overrightarrow{AB} = L\,\vec{x}$.
- [4] Moment en $A$ : $L\,\vec{x} \wedge (-F\,\vec{y} + H\,\vec{z}) = -F\,L\,\vec{z} - H\,L\,\vec{y}$, car $\vec{x} \wedge \vec{y} = \vec{z}$ et $\vec{x} \wedge \vec{z} = -\vec{y}$.
- [2] Donc $M_{fz} = -F\,L = -9{,}81 \times 10^6$ N·mm et $M_{fy} = -H\,L = -490\,500$ N·mm.
- [3] On remplace dans la formule de la flexion déviée, avec $N = 0$ :

  $$\sigma = \frac{F\,L\,y}{I_{Gz}} - \frac{H\,L\,z}{I_{Gy}}$$

- [4] Les deux termes sont maximaux en valeur absolue aux bouts des semelles, $y = \pm 90$ mm et $z = \pm 45{,}5$ mm.
- [4] Premier terme : $9{,}81 \times 10^6 \times 90/(1\,317 \times 10^4) \approx 67{,}04$ MPa ; second : $490\,500 \times 45{,}5/(101 \times 10^4) \approx 22{,}10$ MPa.
- [2] Coin haut, côté opposé à la poussée ($y = 90$, $z = -45{,}5$) : $\sigma = 67{,}04 + 22{,}10 \approx 89{,}1$ MPa ; coin opposé : $-89{,}1$ MPa ; les deux autres : $\pm 44{,}9$ MPa.
- [3] Inclinaison de la charge : $\tan\alpha = M_{fy}/M_{fz} = H/F = 0{,}05$ ; axe neutre :

  $$\tan\beta = \frac{I_{Gz}}{I_{Gy}}\,\tan\alpha = \frac{1\,317}{101} \times 0{,}05 \approx 0{,}652$$

- [4] La calculatrice donne $\alpha = \arctan 0{,}05 \approx 2{,}9°$ et $\beta = \arctan 0{,}652 \approx 33{,}1°$.
- [3] Effort maximal : $67{,}04 + H\,L\,v_z/I_{Gy} \leq R_{pe}$ ; on retranche 67,04, puis on multiplie par $I_{Gy}/(L\,v_z) > 0$ :

  $$H \leq \frac{(78{,}33 - 67{,}04) \times 101 \times 10^4}{2\,000 \times 45{,}5}$$

- [1] Résultat :

  $$\sigma_{\max} \approx 89{,}1 \text{ MPa} \qquad \beta \approx 33{,}1° \qquad H_{\max} \approx 125 \text{ N}$$

::::

**Conclusion.** Avec $H = 245$ N, $\sigma_{\max} \approx 89{,}1$ MPa dépasse $R_{pe} \approx 78{,}3$ MPa : le bras IPE 180 ne supporte pas une poussée de 5 % de la charge ; l'axe neutre tourne de 33,1° pour une charge inclinée de 2,9° ; l'effort latéral admissible est d'environ 125 N.

:::

```python run
import math

MASS = 500.0             # kg, charge du palan
GRAVITY = 9.81           # m/s2
PUSH_RATIO = 0.05        # poussée de l'opérateur, en fraction de F
ARM = 2000.0             # mm
I_STRONG = 1317e4        # mm4, IGz de l'IPE 180 (Stad)
I_WEAK = 101e4           # mm4, IGy de l'IPE 180 (Stad)
HALF_H, HALF_B = 90.0, 45.5   # mm, v_y et v_z
RPE = 235 / 3            # MPa, S235 avec s = 3

load = MASS * GRAVITY                    # N
push = PUSH_RATIO * load                 # N
sigma_strong = load * ARM * HALF_H / I_STRONG
sigma_weak = push * ARM * HALF_B / I_WEAK
tan_alpha = push / load
alpha = math.degrees(math.atan(tan_alpha))
beta = math.degrees(math.atan(I_STRONG / I_WEAK * tan_alpha))
push_max = (RPE - sigma_strong) * I_WEAK / (ARM * HALF_B)
print(f"flexion autour de z : {sigma_strong:.2f} MPa")
print(f"flexion autour de y : {sigma_weak:.2f} MPa")
print(f"coin le plus tendu : {sigma_strong + sigma_weak:.1f} MPa")
print(f"autres coins : ±{sigma_strong - sigma_weak:.1f} MPa")
print(f"alpha = {alpha:.1f}°, beta = {beta:.1f}°")
print(f"H max = {push_max:.0f} N, soit {100 * push_max / load:.1f} % de F")
```

![Exercice 2, bras IPE 180 poussé sur le côté : section d'encastrement vue suivant x (z vers la droite, y vers le haut, x s'enfonce dans la feuille), à l'échelle (congés non dessinés) ; F = 4 905 N vers le bas et H = 245 N suivant z donnent M_fz = −9 810 N·m et M_fy = −490,5 N·m ; l'axe neutre passe par G et fait β = 33,1° avec z ; contraintes aux bouts des semelles : 89,1 MPa (haut gauche), 44,9 MPa (haut droite), −44,9 MPa (bas gauche), −89,1 MPa (bas droite)](img/fco-ex2-ipe.svg)

**Sur le schéma.**

- **Flèches orange.** La charge et la poussée, dans la même vue que la section : la résultante n'est inclinée que de 2,9°.
- **Tirets verts.** L'axe neutre, incliné de 33,1° : il tourne vers l'axe faible $\vec{y}$.
- **Coins.** 89,1 MPa en haut à gauche, $-89{,}1$ MPa en bas à droite, $\pm 44{,}9$ MPa sur les deux autres.
- **Interprétation.** L'IPE est 13 fois moins raide autour de $\vec{y}$ : une petite poussée suffit à dépasser $R_{pe}$. On limite la poussée, ou l'on choisit un profilé plus large (HEA).

## Exercice 3 — Le poteau quand le bras tourne (exercice pivot : choisir le tube du poteau en flexion déviée)

La potence est pivotante : le bras peut faire n'importe quel angle $\theta$ avec $\vec{y}$, en tournant de $\vec{y}$ vers $\vec{z}$. On reprend le repère de l'exemple travaillé ($\vec{x}$ vertical vers le haut) et les tubes carrés 140 × 140 × 8 et 150 × 150 × 8 du catalogue (EN 10210), en acier S235, avec $s = 3$.

![Montage de l'exercice pivot, vue de dessus à l'échelle : poteau en tube carré au centre O, bras IPE 180 de L = 2 m tourné de l'angle θ autour du poteau (ici θ = 45°), position θ = 0 en pointillé le long de y ; la charge F = 4 905 N, au bout du bras, est dirigée vers le bas (elle s'enfonce dans la feuille) ; y vers la droite, z vers le haut, x vers le lecteur ; en encart, les deux tubes essayés, 140 × 140 × 8 et 150 × 150 × 8](img/fco-montage-ex3.svg)

1. Écrire $N$, $M_{fy}$ et $M_{fz}$ au pied du poteau en fonction de $\theta$.
2. Exprimer la contrainte de compression au coin le plus sollicité, pour $0 \leq \theta \leq 90°$, et trouver l'angle le plus défavorable.
3. Vérifier les deux tubes. Pour quels angles le tube 140 × 140 × 8 ne convient-il pas ?
4. Choisir le tube et situer l'axe neutre pour $\theta = 45°$.

**Solution**

1. **Torseur.** $N = -F$, $M_{fz} = F\,L\cos\theta$, $M_{fy} = -F\,L\sin\theta$.
2. **Coin le plus comprimé.** $|\sigma|_{\max} = F/S + (F\,L\,v/I)(\cos\theta + \sin\theta)$, maximale pour $\theta = 45°$, où la flexion est multipliée par $\sqrt{2}$.
3. **Tubes.** Tube 140 : 82,1 MPa à 45°, $> 78{,}3$ MPa ; il ne convient pas entre 27,4° et 62,6° (et dans les positions symétriques). Tube 150 : 70,9 MPa au plus, il convient partout.
4. **Choix.** Tube **150 × 150 × 8** ; à 45°, l'axe neutre est la diagonale perpendiculaire au bras, décalée de 1,66 mm.

::: demonstration

**Données.** $F = 4\,905$ N ; $L = 2\,000$ mm ; $F\,L = 9{,}81 \times 10^6$ N·mm ; tube 140 : $S = 4\,160$ mm², $I = 1\,200 \times 10^4$ mm⁴, $v = 70$ mm ; tube 150 : $S = 4\,480$ mm², $I = 1\,490 \times 10^4$ mm⁴, $v = 75$ mm ; $I_{Gy} = I_{Gz} = I$ ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** $N(\theta)$, $M_{fy}(\theta)$, $M_{fz}(\theta)$, la contrainte maximale en fonction de $\theta$, son maximum et le tube à retenir.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne les moments, la formule de la flexion déviée donne la fonction $\sigma(\theta)$ au coin, et une formule d'addition donne son maximum.

:::: calcul Contrainte au coin du poteau en fonction de θ
- [3] Le bout du bras est en $B$, avec $\overrightarrow{GB} = a\,\vec{x} + L\cos\theta\,\vec{y} + L\sin\theta\,\vec{z}$ ; il porte $-F\,\vec{x}$ ; $a$ est la hauteur de $B$ au-dessus de la coupure.
- [4] Moment en $G$ : la composante sur $\vec{x}$ ne compte pas ($\vec{x} \wedge \vec{x} = \vec{0}$) ; $\vec{y} \wedge \vec{x} = -\vec{z}$ et $\vec{z} \wedge \vec{x} = \vec{y}$, donc :

  $$\overrightarrow{GB} \wedge (-F\,\vec{x}) = F\,L\cos\theta\,\vec{z} - F\,L\sin\theta\,\vec{y}$$

- [2] Donc $N = -F$, $M_{fz} = F\,L\cos\theta$ et $M_{fy} = -F\,L\sin\theta$.
- [3] On remplace dans la formule de la flexion déviée, avec $I_{Gy} = I_{Gz} = I$ :

  $$\sigma(y, z) = -\frac{F}{S} - \frac{F\,L}{I}\,(y\cos\theta + z\sin\theta)$$

- [4] Pour $0 \leq \theta \leq 90°$, $\cos\theta \geq 0$ et $\sin\theta \geq 0$ : la parenthèse est la plus grande au coin $y = z = v$, côté bras.
- [3] Au coin le plus comprimé, la valeur absolue de la contrainte est donc la fonction :

  $$|\sigma|_{\max}(\theta) = \frac{F}{S} + \frac{F\,L\,v}{I}\,(\cos\theta + \sin\theta)$$

- [4] Formule d'addition : $\sin(\theta + 45°) = \sin\theta\cos 45° + \cos\theta\sin 45° = (\sin\theta + \cos\theta)/\sqrt{2}$, donc $\cos\theta + \sin\theta = \sqrt{2}\,\sin(\theta + 45°)$.
- [4] Un sinus vaut au plus 1, atteint pour $\theta + 45° = 90°$ : le maximum est $\sqrt{2}$, en $\theta = 45°$.
- [2] Tube 140 : $F/S \approx 1{,}179$ MPa et $F\,L\,v/I = 9{,}81 \times 10^6 \times 70/(1\,200 \times 10^4) \approx 57{,}23$ MPa, d'où, à 45° :

  $$|\sigma|_{\max} = 1{,}179 + 57{,}23 \times \sqrt{2} \approx 82{,}1 \text{ MPa}$$

- [3] Angles où le tube 140 dépasse $R_{pe}$ : on résout $1{,}179 + 57{,}23\,\sqrt{2}\,\sin(\theta + 45°) = 78{,}33$, soit $\sin(\theta + 45°) \approx 0{,}953\,3$.
- [4] La calculatrice donne $\theta + 45° \approx 72{,}4°$ ou $180° - 72{,}4° = 107{,}6°$, d'où $\theta \approx 27{,}4°$ ou $\theta \approx 62{,}6°$.
- [2] Tube 150 : $F/S \approx 1{,}095$ MPa et $F\,L\,v/I = 9{,}81 \times 10^6 \times 75/(1\,490 \times 10^4) \approx 49{,}38$ MPa, d'où, à 45° :

  $$|\sigma|_{\max} = 1{,}095 + 49{,}38 \times \sqrt{2} \approx 70{,}9 \text{ MPa}$$

- [3] Axe neutre du tube 150 à 45° : $\sigma = 0$ donne $y\cos\theta + z\sin\theta = -I/(S\,L) = -1{,}49 \times 10^7/(4\,480 \times 2\,000) \approx -1{,}66$ mm.
- [1] Résultat :

  $$\text{tube 140 : } 82{,}1 \text{ MPa} > 78{,}3 \text{ MPa} \qquad \text{tube 150 : } 70{,}9 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

Au coin opposé, la contrainte de traction vaut $57{,}23\sqrt{2} - 1{,}18 \approx 79{,}7$ MPa pour le tube 140, aussi trop forte, et $68{,}7$ MPa pour le tube 150. La fonction a une période de 90° : les positions dangereuses du tube 140 se répètent autour de 135°, 225° et 315°.

**Conclusion.** Le tube 140 × 140 × 8 atteint 82,1 MPa quand le bras est sur une diagonale et dépasse $R_{pe} \approx 78{,}3$ MPa entre 27,4° et 62,6° (modulo 90°) ; le tube 150 × 150 × 8 reste sous 70,9 MPa dans toutes les positions. À 45°, son axe neutre est perpendiculaire au bras, à 1,66 mm de $G$.

:::

```python run
import math

MASS = 500.0             # kg, charge du palan
GRAVITY = 9.81           # m/s2
ARM = 2000.0             # mm
RPE = 235 / 3            # MPa, S235 avec s = 3
PHASE = 45.0             # degrés : cos θ + sin θ = √2 sin(θ + 45°)
TUBES = {"140 x 140 x 8": (4160.0, 1200e4, 70.0),
         "150 x 150 x 8": (4480.0, 1490e4, 75.0)}   # S (mm2), I (mm4), v (mm)

load = MASS * GRAVITY    # N
for name, (area, inertia, half_side) in TUBES.items():
    sigma_normal = load / area
    sigma_bending = load * ARM * half_side / inertia
    sigma_at_0 = sigma_normal + sigma_bending
    sigma_at_45 = sigma_normal + sigma_bending * math.sqrt(2)
    print(f"tube {name} : {sigma_at_0:.1f} MPa à 0°,"
          f" {sigma_at_45:.1f} MPa à 45°")
    if sigma_at_45 > RPE:
        sine = (RPE - sigma_normal) / (sigma_bending * math.sqrt(2))
        angle = math.degrees(math.asin(sine))          # θ + 45°
        theta_low = angle - PHASE
        theta_high = 180 - angle - PHASE
        print(f"  dépasse Rpe entre {theta_low:.1f}° et {theta_high:.1f}°")
area, inertia, half_side = TUBES["150 x 150 x 8"]
neutral_offset = inertia / (area * ARM)
print(f"axe neutre à {neutral_offset:.2f} mm de G")
```

![Exercice pivot, contrainte maximale de compression dans le poteau en fonction de l'angle θ du bras, graphe exact |σ| max = F/S + (F L v / I)(|cos θ| + |sin θ|) pour θ de 0 à 180° : tube 140 × 140 × 8 en violet (58,4 MPa à 0°, 82,1 MPa à 45° et 135°), tube 150 × 150 × 8 en bleu (50,5 MPa à 0°, 70,9 MPa à 45°) ; tirets rouges : Rpe = 78,3 MPa ; le tube 140 dépasse Rpe entre 27,4° et 62,6° (et de 117,4° à 152,6°)](img/fco-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe violette.** Le tube 140 part de 58,4 MPa à 0° et monte à 82,1 MPa sur la diagonale : il passe au-dessus de $R_{pe}$ entre 27,4° et 62,6°.
- **Courbe bleue.** Le tube 150 culmine à 70,9 MPa : il reste sous $R_{pe}$ pour tous les angles.
- **Creux à 0°, 90° et 180°.** Le bras est alors dans l'axe $\vec{y}$ ou $\vec{z}$ : on retrouve la flexion droite, la position la plus favorable.
- **Interprétation.** Une seule vérification à $\theta = 0$ aurait accepté le tube 140 ; c'est la flexion déviée qui impose le tube 150.

**Décision : on retient pour le poteau un tube carré 150 × 150 × 8 (NF EN 10210, S235) ; dans la position la plus défavorable du bras, il travaille à 70,9 MPa pour 78,3 MPa permis, soit 91 %. Il reste à vérifier qu'il ne flambe pas (fil 4).**

# Ce qu'il faut retenir

- Dans le domaine élastique et en petites déformations, on additionne les contraintes dues à chaque composante du torseur : c'est le principe de superposition.
- Flexion composée, contrainte et axe neutre :
  - $\boldsymbol{\sigma = N/S - M_{fz}\,y/I_{Gz}}$
  - $\boldsymbol{y_0 = N\,I_{Gz}/(S\,M_{fz})}$
- Flexion déviée, le signe du terme en $M_{fy}$ est positif :
  - $\boldsymbol{\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}}$
- L'axe neutre s'incline davantage que le vecteur moment quand le moment quadratique autour de z est le plus grand :
  - $\boldsymbol{\tan\beta = (I_{Gz}/I_{Gy})\,\tan\alpha}$
- Condition de résistance au coin le plus sollicité :
  - $\boldsymbol{|N|/S + |M_{fz}|/W_{el,z} + |M_{fy}|/W_{el,y} \leq R_{pe}}$
- Noyau central (approfondissement), pour qu'un effort normal ne change pas de signe de contrainte :
  - $\boldsymbol{e \leq W_{el}/S}$
- Une charge qui change de direction se vérifie dans toutes ses positions : pour un tube carré, la diagonale multiplie la flexion par $\sqrt{2}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire les sollicitations d'un poteau chargé par un bras | $N = -F$, $M_{fz} = F\,L\cos\theta$, $M_{fy} = -F\,L\sin\theta$ | Exercice 3 |
| Calculer la contrainte en flexion composée | $\sigma = N/S - M_{fz}\,y/I_{Gz}$ | Les formules |
| Situer l'axe neutre | $y_0 = N\,I_{Gz}/(S\,M_{fz})$ | Exemple travaillé |
| Calculer la contrainte en flexion déviée | $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$ | Les formules |
| Trouver l'inclinaison de l'axe neutre | $\tan\beta = (I_{Gz}/I_{Gy})\tan\alpha$ | Exercice 2 |
| Vérifier une section | $\lvert N\rvert/S + \lvert M_{fz}\rvert/W_{el,z} + \lvert M_{fy}\rvert/W_{el,y} \leq R_{pe}$ | Les formules |
| Éviter toute traction dans un pilier | $e \leq W_{el}/S$ ($h/6$ pour un rectangle) | Approfondissement |
| Trouver la position la plus défavorable d'un bras | $\cos\theta + \sin\theta = \sqrt{2}\sin(\theta + 45°)$ | Exercice 3 |

# Ressources et liens

- [YouTube — flexion composée, contrainte normale et axe neutre](https://www.youtube.com/results?search_query=flexion+compos%C3%A9e+rdm+axe+neutre)
- [YouTube — flexion déviée, cours et exercice de RDM](https://www.youtube.com/results?search_query=flexion+d%C3%A9vi%C3%A9e+rdm+exercice)
- [YouTube — noyau central d'une section](https://www.youtube.com/results?search_query=noyau+central+section+rdm)
- [Tata Steel — Blue Book, tubes carrés EN 10210 (S, I, Wel)](https://web.archive.org/web/20240514162527/https://www.tatasteeleurope.com/construction/products/tube/structural-hollow-sections/blue-book/shs/celsius-s460nh)
- [Murray Steel Products — tubes carrés finis à chaud EN 10210](https://murraysteelproducts.com/offers/structural/hot-finished-square-hollow-sections)
- [Stad — caractéristiques des poutrelles IPE](https://www.stad.fr/types-profils-ipe)
- [Bibm@th — formules de trigonométrie](https://web.archive.org/web/20260809003037/https://www.bibmath.net/index.php)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
