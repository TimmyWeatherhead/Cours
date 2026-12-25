---
id: Timmy-RDM-CMP-FTRA-001
titre: Flexion composée et flexion déviée
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, flexion composée, flexion déviée, superposition, axe neutre, noyau central, poteau]
metiers: [Conception mécanique et calcul]
ordre: 1
resume: Une pièce réelle est souvent tirée ou comprimée et pliée à la fois. Tant que le métal reste élastique, on additionne les contraintes de chaque effet. Ce cours montre où la somme est la plus forte, pourquoi la ligne sans contrainte se décale, et ce qui change quand la charge tourne. On choisit ainsi le poteau d'une potence dont le bras pivote.
---

> **Fil rouge 3 (sollicitations composées)** · **Vient de** : [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md), [traction et compression](../fil-1-bases/traction-compression.md), [moments quadratiques](../fil-2-flexion/moments-quadratiques.md) · outil mathématique : [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md) (angle le plus défavorable) · **Sert à** : [flexion et torsion des arbres](flexion-torsion-arbres.md), [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) (qui reprennent le poteau), [flambement](../fil-4-stabilite-energie/flambement.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures », point « Dimensionner en sollicitations composées »

**À la fin de ce cours, vous saurez :**

- additionner une traction ou une compression et une flexion (exercices 1, 2 et 4) ;
- situer l'axe neutre et dire quelle zone est tendue (exercices 2, 3 et 4) ;
- trouver le coin le plus chargé quand la flexion est déviée (exercices 3 et 5) ;
- choisir une section pour toutes les positions d'une charge (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un poteau comprimé et fléchi à la fois

Revenons à la potence d'atelier. Le palan, au bout du bras de $L = 2$ m, porte $F = 4\,905$ N. Le bras est encastré en haut du poteau, qui est lui-même encastré dans le sol.

On coupe le poteau à une hauteur quelconque et on écrit le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md). Pour le poteau, l'axe $\vec{x}$ est vertical vers le haut, et $\vec{y}$ horizontal vers le bras. $\vec{z} = \vec{x} \wedge \vec{y}$ complète le repère direct : sur la vue de face, il s'enfonce dans la feuille.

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

::: demonstration La somme des deux contraintes

**Données.** Une section de centre de gravité $G$ porte $N$ et $M_{fz}$. Le matériau est élastique et les déformations sont petites.

**On cherche.** La contrainte normale $\sigma$ à la cote $y$.

**Raisonnement.** Démonstration directe : on ajoute les contraintes que chaque effort crée seul, puis on contrôle que la somme redonne bien $N$ et $M_{fz}$.

:::: calcul Superposition de la traction et de la flexion
- [3] L'effort normal seul donne $\sigma_1 = N/S$. Le moment seul donne $\sigma_2 = -M_{fz}\,y/I_{Gz}$. Le principe de superposition donne :

  $$\sigma = \sigma_1 + \sigma_2$$

- [4] Contrôle de la résultante : $\int_S y\,dS = 0$, car $y$ est mesuré depuis $G$. Il reste $\int_S \sigma\,dS = N$.
- [4] Contrôle du moment : le terme constant ne donne rien, pour la même raison. Il reste $-\int_S y\,\sigma\,dS = (M_{fz}/I_{Gz})\int_S y^2\,dS = M_{fz}$.
- [1] Résultat :

  $$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}}$$

::::

**Conclusion.** La contrainte, en MPa, est la somme d'une constante et d'un terme proportionnel à $y$.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Champ de contraintes (flexion traction) », p. 41](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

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

::: demonstration La cote de l'axe neutre

**Données.** La contrainte $\sigma(y) = N/S - M_{fz}\,y/I_{Gz}$, avec $M_{fz}$ non nul.

**On cherche.** La cote $y_0$ où $\sigma$ s'annule.

**Raisonnement.** Démonstration directe : on résout une équation du premier degré.

:::: calcul Position de l'axe neutre en flexion composée
- [3] On cherche la cote $y_0$ où la contrainte s'annule :

  $$\frac{N}{S} - \frac{M_{fz}\,y_0}{I_{Gz}} = 0$$

- [4] On ajoute $M_{fz}\,y_0/I_{Gz}$ aux deux membres :

  $$\frac{M_{fz}\,y_0}{I_{Gz}} = \frac{N}{S}$$

- [4] On multiplie par $I_{Gz}$ puis on divise par $M_{fz}$, non nul.
- [1] Résultat :

  $$y_0 = \frac{N\,I_{Gz}}{S\,M_{fz}}$$

::::

**Conclusion.** L'axe neutre est à la cote $y_0$, en mm, du côté où la flexion s'oppose à l'effort normal.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Champ de contraintes (flexion traction) », p. 41](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte ; l'axe neutre en est déduit pour ce cours.

:::

**Ce que cela représente.**

- **Données.** La barre précédente : $N = 48\,000$ N, $I_{Gz} = 5{,}76 \times 10^6$ mm⁴, $S = 4\,800$ mm², $M_{fz} = -1{,}2 \times 10^6$ N·mm.
- **Méthode.** On remplace :

  $$y_0 = \frac{48\,000 \times 5{,}76 \times 10^6}{4\,800 \times (-1{,}2 \times 10^6)}$$

- **Résultat.** $y_0 = -48$ mm : l'axe neutre est descendu de 48 mm, il reste dans la section ($|y_0| < 60$ mm).
- **Interprétation.** Plus $N$ est grand devant $M_{fz}$, plus l'axe neutre s'éloigne de $G$ ; s'il sort de la section, toute la section travaille dans le même sens.

## La condition de résistance en flexion composée

La contrainte est une fonction affine de $y$ : elle est extrême sur les fibres les plus éloignées, $y = \pm v$. La plus grande valeur absolue vaut, avec $W_{el} = I_{Gz}/v$ :

$$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el}} \leq R_{pe}$$

::: demonstration La contrainte la plus grande

**Données.** La contrainte $\sigma(y) = N/S - M_{fz}\,y/I_{Gz}$ sur une section dont les deux fibres extrêmes sont à la même distance $v$ de $G$.

**On cherche.** La plus grande valeur de $|\sigma|$.

**Raisonnement.** Démonstration directe : on compare les valeurs aux deux bords.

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

**Conclusion.** La contrainte la plus grande, en MPa, est la somme des deux valeurs absolues.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Champ de contraintes (flexion traction) », p. 41](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte ; le maximum en est déduit pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Barre précédente : $|N|/S = 10$ MPa ; $W_{el} = I_{Gz}/v = 5{,}76 \times 10^6/60 = 96\,000$ mm³ ; acier S235 avec $s = 3$, soit $R_{pe} = 235/3 \approx 78{,}3$ MPa.
- **Méthode.** $\sigma_{\max} = |N|/S + |M_{fz}|/W_{el} = 10 + 1{,}2 \times 10^6/96\,000 = 10 + 12{,}5$.
- **Résultat.** $\sigma_{\max} = 22{,}5$ MPa $\leq 78{,}3$ MPa : la barre résiste.
- **Interprétation.** Aux deux bords, $\sigma = N/S \pm |M_{fz}|/W_{el}$ ; la fibre où les deux termes ont le même signe est la plus chargée.

Si $G$ n'est pas à mi-hauteur, comme dans un T, cette formule ne suffit plus : on calcule les deux faces séparément (exercice 7).

Le coefficient $s = 3$ est un choix pédagogique pour un appareil de levage, le même que dans tout le fil rouge. Pour une pièce **comprimée et élancée**, comme un poteau, la condition de résistance ne suffit pas : il faut aussi vérifier le [flambement](../fil-4-stabilite-energie/flambement.md).

## Approfondissement : le noyau central

Une charge de compression posée sur un pilier en maçonnerie ne doit créer **aucune traction**, car la maçonnerie ne la supporte pas. On cherche donc la zone où l'on peut appliquer l'effort normal sans que la contrainte change de signe : c'est le **noyau central** de la section.

Pour un effort $N$ appliqué sur l'axe $\vec{y}$, à la distance $e$ de $G$, la contrainte garde le même signe partout si :

$$e \leq \frac{W_{el}}{S}$$

::: demonstration La limite du noyau central

**Données.** Un effort $N$ appliqué sur l'axe $\vec{y}$, à la distance $e$ de $G$ ; une section symétrique, de fibres extrêmes $\pm v$.

**On cherche.** Les valeurs de $e$ pour lesquelles $\sigma$ garde le même signe dans toute la section.

**Raisonnement.** Démonstration directe : on écrit la contrainte sur la fibre la moins chargée.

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

**Conclusion.** Tant que $e$, en mm, ne dépasse pas $W_{el}/S$, la section travaille dans un seul sens. Le calcul est le même pour une compression, en changeant tous les signes.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Champ de contraintes (flexion traction) », p. 41](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte ; la limite en est déduite pour ce cours.

:::

Sur l'axe $\vec{z}$, le même calcul donne $e \leq b/6$. Entre ces quatre sommets, la limite est faite de segments : le noyau d'un rectangle est un losange.

::: demonstration Le noyau d'un rectangle est un losange

**Données.** Un rectangle de largeur $b$ suivant $\vec{z}$ et de hauteur $h$ suivant $\vec{y}$. L'effort $N$, une traction, est appliqué au point de coordonnées $e_y$ et $e_z$.

**On cherche.** Les points d'application pour lesquels toute la section reste tendue.

**Raisonnement.** Démonstration directe : on ajoute les deux flexions, puis on écrit la condition au coin le moins chargé.

:::: calcul Condition au coin le moins chargé
- [3] Chaque écart crée une flexion ; à la cote $(y, z)$, la contrainte vaut :

  $$\sigma = \frac{N}{S}\left(1 + \frac{12\,e_y\,y}{h^2} + \frac{12\,e_z\,z}{b^2}\right)$$

- [4] On a utilisé $I_{Gz}/S = h^2/12$ et $I_{Gy}/S = b^2/12$.
- [3] La plus petite valeur est atteinte à un coin, où $e_y\,y = -|e_y|\,h/2$ et $e_z\,z = -|e_z|\,b/2$. Elle est positive ou nulle si :

  $$1 - \frac{6\,|e_y|}{h} - \frac{6\,|e_z|}{b} \geq 0$$

- [1] Résultat :

  $$\frac{|e_y|}{h/6} + \frac{|e_z|}{b/6} \leq 1$$

::::

**Conclusion.** C'est un losange de demi-diagonales $h/6$ et $b/6$, en mm. Pour une compression, tous les signes changent et la condition reste la même.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion déviée : champ de contraintes », p. 44-45](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte ; la limite en est déduite pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm ; poteau en tube 150 × 150 × 8, $S = 4\,480$ mm², $W_{el} = I_{Gz}/v = 1\,490 \times 10^4/75$ mm³.
- **Méthode.** Rectangle : $e_y = h/6 = 120/6$ et $e_z = b/6 = 40/6$. Tube : $W_{el}/S = 198\,667/4\,480$.
- **Résultat.** Noyau du rectangle : losange de demi-diagonales 20 mm et 6,7 mm. Tube : $W_{el}/S \approx 44{,}4$ mm.
- **Interprétation.** La charge à 25 mm sort du noyau : une petite zone est comprimée ($-2{,}5$ MPa). Le poteau porte la charge à 2 000 mm de $G$ : il est loin de son noyau.

![Noyau central de la section rectangulaire 40 × 120 mm, vue suivant x : losange orange de sommets y = ±h/6 = ±20 mm et z = ±b/6 ≈ ±6,7 mm ; le point P, à e = 25 mm de G, est hors du noyau ; pour le tube 150 × 150 × 8 du poteau, W/S ≈ 44,4 mm alors que le bras porte la charge à 2 000 mm de G](img/fco-noyau.svg)

## La flexion déviée : deux moments fléchissants

Quand le moment fléchissant n'est porté ni par $\vec{y}$ ni par $\vec{z}$, on le décompose sur $\vec{y}$ et $\vec{z}$ : $M_{fy}$ et $M_{fz}$. Avec $\vec{y}$ et $\vec{z}$ axes de symétrie de la section (rectangle, tube, profilé en I dit IPE), la superposition donne :

$$\sigma = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}} + \frac{M_{fy}\,z}{I_{Gy}}$$

Attention aux signes : le terme en $M_{fz}$ porte un signe **moins**, le terme en $M_{fy}$ un signe **plus**. Cela vient du produit vectoriel, comme le montre la démonstration ci-dessous.

::: demonstration La contrainte sous deux moments

**Données.** Section droite de centre de gravité $G$, dont $\vec{y}$ et $\vec{z}$ sont des axes de symétrie ; torseur de cohésion réduit à $N$, $M_{fy}$, $M_{fz}$ ; domaine élastique et petites déformations.

**On cherche.** La contrainte normale $\sigma(y, z)$ en tout point de la section.

**Raisonnement.** Démonstration directe : on calcule le moment des petites forces $\sigma\,dS\,\vec{x}$, puis on vérifie qu'une contrainte affine en $y$ et $z$ redonne exactement $N$, $M_{fy}$ et $M_{fz}$.

:::: calcul Contrainte normale en flexion déviée composée
- [3] Le point $P$ de coordonnées $(0\,;\,y\,;\,z)$ porte la force $\sigma\,dS\,\vec{x}$. Son moment en $G$ est :

  $$\overrightarrow{GP} \wedge \sigma\,dS\,\vec{x} = (y\,\vec{y} + z\,\vec{z}) \wedge \sigma\,dS\,\vec{x}$$

- [4] La base est directe : $\vec{y} \wedge \vec{x} = -\vec{z}$ et $\vec{z} \wedge \vec{x} = \vec{y}$.
- [3] On somme sur la section : la composante sur $\vec{z}$ donne $M_{fz}$, celle sur $\vec{y}$ donne $M_{fy}$ :

  $$M_{fz} = -\int_S y\,\sigma\,dS \qquad M_{fy} = \int_S z\,\sigma\,dS$$

- [3] Les sections restent planes (hypothèse de Navier-Bernoulli, vue avec le [modèle poutre](../fil-1-bases/hypotheses-modele-poutre.md)) et le matériau suit la loi de Hooke. Donc $\sigma$ est une fonction affine de $y$ et $z$, que l'on écrit $\sigma = a + b\,y + c\,z$.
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

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion déviée : champ de contraintes », p. 44-45](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Limite.** Cette formule exige que $\vec{y}$ et $\vec{z}$ soient les axes principaux de la section. Un axe de symétrie en est toujours un. Pour une cornière à ailes inégales, il faut d'abord chercher ces axes.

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

::: demonstration L'inclinaison de l'axe neutre

**Données.** Une section en flexion déviée, sans effort normal ; $\vec{y}$ et $\vec{z}$ sont ses axes principaux ; $M_{fz}$ n'est pas nul.

**On cherche.** L'angle $\beta$ de l'axe neutre avec $\vec{z}$.

**Raisonnement.** Démonstration directe : on cherche les points où la contrainte est nulle.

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

**Conclusion.** L'axe neutre fait avec $\vec{z}$ un angle $\beta$, en degrés, qui ne dépend que du rapport des moments quadratiques et de la direction du moment.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion déviée : champ de contraintes », p. 45](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm : $I_{Gz} = 5{,}76 \times 10^6$ mm⁴, $I_{Gy} = 120 \times 40^3/12 = 0{,}64 \times 10^6$ mm⁴ ; $M_{fz} = -1{,}2$ kN·m, $M_{fy} = -0{,}2$ kN·m.
- **Méthode.** $\tan\alpha = M_{fy}/M_{fz} = -0{,}2/(-1{,}2) = 1/6 \approx 0{,}167$, puis $\tan\beta = (I_{Gz}/I_{Gy})\tan\alpha = 9 \times 1/6 = 1{,}5$.
- **Résultat.** $\alpha \approx 9{,}5°$ mais $\beta \approx 56{,}3°$.
- **Interprétation.** Si $I_{Gy} \neq I_{Gz}$, l'axe neutre n'est plus parallèle au vecteur moment : il tourne vers l'axe de plus faible moment quadratique, ici $\vec{y}$.

Avec un effort normal, l'axe neutre garde la même inclinaison $\beta$ mais ne passe plus par $G$ : il est décalé, comme en flexion composée.

![Axe neutre incliné dans une section rectangulaire 40 × 120 mm, vue suivant x (z vers la droite, y vers le haut, x s'enfonce dans la feuille), N = 0, M_fz = −1,2 kN·m et M_fy = −0,2 kN·m : le vecteur moment M fait α = 9,5° avec z, l'axe neutre fait β = 56,3° avec z car I_Gz = 9 I_Gy ; contraintes aux coins : 18,75 MPa (haut gauche), 6,25 MPa (haut droite), −6,25 MPa (bas gauche), −18,75 MPa (bas droite)](img/fco-axe-incline.svg)

## Le point le plus sollicité

La contrainte est une fonction affine de $y$ et de $z$. Prenons une section qui remplit les coins de son rectangle enveloppe : un rectangle, un tube ou un profilé en I. La contrainte y est extrême en un **coin**. En posant $W_{el,z} = I_{Gz}/v_y$ et $W_{el,y} = I_{Gy}/v_z$ :

$$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el,z}} + \frac{|M_{fy}|}{W_{el,y}} \leq R_{pe}$$

::: demonstration La contrainte au coin

**Données.** La contrainte en flexion déviée ; une section symétrique qui remplit les coins de son rectangle enveloppe.

**On cherche.** La plus grande valeur de $|\sigma|$.

**Raisonnement.** Démonstration directe : on majore les trois termes, puis on montre que la borne est atteinte.

:::: calcul Plus grande contrainte en flexion déviée
- [3] Tout point de la section vérifie $|y| \leq v_y$ et $|z| \leq v_z$, où $v_y$ et $v_z$ sont les demi-dimensions du rectangle enveloppe.
- [4] L'inégalité triangulaire, $|a + b + c| \leq |a| + |b| + |c|$, appliquée aux trois termes, donne :

  $$|\sigma| \leq \frac{|N|}{S} + \frac{|M_{fz}|\,|y|}{I_{Gz}} + \frac{|M_{fy}|\,|z|}{I_{Gy}}$$

- [4] On majore $|y|$ par $v_y$ et $|z|$ par $v_z$, puis on reconnaît $W_{el,z} = I_{Gz}/v_y$ et $W_{el,y} = I_{Gy}/v_z$.
- [3] L'égalité a lieu au coin $(\pm v_y\,;\,\pm v_z)$ où les trois termes ont le même signe : il appartient à la section, qui remplit les coins de son rectangle enveloppe.
- [1] Résultat :

  $$\sigma_{\max} = \frac{|N|}{S} + \frac{|M_{fz}|}{W_{el,z}} + \frac{|M_{fy}|}{W_{el,y}}$$

::::

**Conclusion.** La contrainte la plus grande, en MPa, est celle du coin où les trois effets ont le même signe.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion déviée : champ de contraintes », p. 44-45](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte ; le maximum en est déduit pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Barre 40 × 120 mm : $W_{el,z} = 96\,000$ mm³, $W_{el,y} = 0{,}64 \times 10^6/20 = 32\,000$ mm³ ; $N = 0$, $|M_{fz}| = 1{,}2 \times 10^6$ N·mm, $|M_{fy}| = 0{,}2 \times 10^6$ N·mm.
- **Méthode.** $\sigma_{\max} = |M_{fz}|/W_{el,z} + |M_{fy}|/W_{el,y} = 1{,}2 \times 10^6/96\,000 + 0{,}2 \times 10^6/32\,000 = 12{,}5 + 6{,}25$.
- **Résultat.** $\sigma_{\max} = 18{,}75$ MPa, au coin haut gauche ($y = 60$ mm, $z = -20$ mm).
- **Interprétation.** Le petit moment $M_{fy}$, six fois plus faible que $M_{fz}$, ajoute 50 % : il agit sur l'axe faible.

Un tube réel a des coins arrondis : la matière s'arrête un peu avant le coin théorique. Le calcul au coin vif est donc du côté de la sécurité.

Pour trouver le coin, on regarde le signe de chaque terme. Au coin le plus tendu, les trois termes sont positifs. Au coin le plus comprimé, ils sont tous négatifs.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $N$ | effort normal, positif en traction (N) | $-4\,905$ N dans le poteau de la potence |
| $M_{fz}$, $M_{fy}$ | moments fléchissants autour de $\vec{z}$ et de $\vec{y}$ (N·mm) | $F\,L\cos\theta$ et $-F\,L\sin\theta$ au pied du poteau |
| $S$ | aire de la section (mm²) | 4 480 mm² pour le tube 150 × 150 × 8 |
| $I_{Gz}$, $I_{Gy}$ | moments quadratiques autour de $(G, \vec{z})$ et $(G, \vec{y})$ (mm⁴) | 1 317 et 101 cm⁴ pour l'IPE 180 |
| $W_{el,z}$, $W_{el,y}$ | modules de flexion $I_{Gz}/v_y$ et $I_{Gy}/v_z$ (mm³) | 146,3 et 22,2 cm³ pour l'IPE 180 |
| $y_0$ | position de l'axe neutre en flexion composée (mm) | $-1{,}44$ mm pour le poteau en tube 140 × 140 × 8 |
| $\alpha$, $\beta$ | angles du vecteur moment et de l'axe neutre avec $\vec{z}$ | 2,9° et 33,1° pour le bras poussé de l'exercice 3 |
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
    T --> E["Flambement"]
```

Ce cours assemble trois outils déjà vus :

- la [traction et la compression](../fil-1-bases/traction-compression.md) donnent la contrainte uniforme $N/S$ ;
- les [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md) donnent $-M_{fz}\,y/I_{Gz}$ et le module de flexion ;
- les [moments quadratiques](../fil-2-flexion/moments-quadratiques.md) donnent $I_{Gz}$ et $I_{Gy}$, dont le rapport incline l'axe neutre.

Le cours suivant, [flexion et torsion des arbres](flexion-torsion-arbres.md), ajoute à la contrainte normale de flexion une contrainte tangentielle de torsion : on ne peut plus les additionner, il faut un critère.

Le cours des [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) reprend le poteau retenu ici, le tube 150 × 150 × 8. Le poteau comprimé, enfin, se vérifie au [flambement](../fil-4-stabilite-energie/flambement.md).

# Exemple travaillé

**Le bras de la potence est dans l'axe $\vec{y}$ ($\theta = 0$) et porte la charge maximale, $F = 4\,905$ N à $L = 2$ m. On choisit le poteau dans la série des tubes carrés finis à chaud de 8 mm d'épaisseur (norme NF EN 10210-2), en acier S235, avec $s = 3$.**

Les caractéristiques des tubes viennent du catalogue Tata Steel, recoupé avec celui de Murray Steel Products :

- **120 × 120 × 8.** $W_{el} = 121$ cm³.
- **140 × 140 × 8.** $S = 41{,}6$ cm², $I = 1\,200$ cm⁴ et $W_{el} = 171$ cm³.
- **150 × 150 × 8.** $S = 44{,}8$ cm², $I = 1\,490$ cm⁴ et $W_{el} = 199$ cm³.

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

**Décision provisoire : le tube 140 × 140 × 8 convient quand le bras est dans l'axe $\vec{y}$. Mais le bras tourne : l'exercice 6 vérifie toutes ses positions.**

# Pièges classiques

> **Piège classique** : perdre un signe. **Copie fautive :** « exercice 2 : $M_{fz} = F\,e$, donc la colonne est comprimée côté presse ». **Diagnostic :** le produit vectoriel donne $M_{fz} = -F\,e$. **Correction :** côté presse, $\sigma = 6{,}25 + 62{,}5 = 68{,}75$ MPa : cette face est tendue.

> **Piège n°2** : laisser l'axe neutre en $G$. **Copie fautive :** « exercice 4 : la moitié du pilier est tendue ». **Diagnostic :** l'effort normal décale l'axe neutre. **Correction :** pour $e = 75$ mm, il est à 100 mm de $G$, et la bande tendue ne fait que 50 mm.

> **Piège n°3** : vérifier une seule position de la charge. **Copie fautive :** « à $\theta = 0$, le tube 140 travaille à 58,4 MPa : il convient ». **Diagnostic :** le bras tourne. **Correction :** à 45°, la flexion est multipliée par $\sqrt{2}$ : 82,1 MPa, au-dessus de 78,3 MPa.

> **Piège n°4** : négliger un petit effort latéral. **Copie fautive :** « exercice 3 : 5 % de la charge, donc 5 % de contrainte en plus ». **Diagnostic :** l'IPE est 13 fois moins raide autour de $\vec{y}$. **Correction :** 22,1 MPa s'ajoutent à 67,0 MPa, soit 33 % de plus.

> **Piège n°5** : prendre une cote pour l'autre dans le noyau central. **Copie fautive :** « barre 40 × 120 : la charge peut s'écarter de 20 mm dans les deux sens ». **Diagnostic :** la limite dépend de l'axe. **Correction :** 20 mm suivant la hauteur, mais $40/6 \approx 6{,}7$ mm suivant la largeur.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tirant d'une chape tiré de travers

**Difficulté : 1/5**

**Énoncé.** Un tirant d'acier de section rectangulaire 20 × 60 mm ($b = 20$ mm suivant $\vec{z}$, $h = 60$ mm suivant $\vec{y}$) est tiré par $N = 24$ kN. À cause d'un défaut de la chape, l'effort passe à $e = 10$ mm au-dessus de $G$ : $M_{fz} = -N\,e$.

1. Calculer $S$, $I_{Gz}$ et la contrainte de traction seule $N/S$.
2. Calculer la contrainte en haut ($y = 30$ mm) et en bas ($y = -30$ mm).
3. Que vaut le rapport $e/h$ ? Que remarque-t-on en bas ?

**Solution**

1. **Section.** $S = 1\,200$ mm², $I_{Gz} = 20 \times 60^3/12 = 360\,000$ mm⁴ et $N/S = 20$ MPa.
2. **Fibres extrêmes.** $M_{fz} = -240\,000$ N·mm ; la flexion apporte $\pm 20$ MPa : 40 MPa en haut, 0 MPa en bas.
3. **Noyau central.** $e/h = 1/6$ : l'effort est juste au bord du noyau central, la fibre du bas n'est plus chargée.

::: demonstration

**Données.** $b = 20$ mm ; $h = 60$ mm ; $N = 24\,000$ N ; $e = 10$ mm ; $M_{fz} = -N\,e$.

**On cherche.** $S$, $I_{Gz}$, $N/S$, puis $\sigma(30)$ et $\sigma(-30)$.

**Raisonnement.** Démonstration directe : on applique la formule de la flexion composée $\sigma = N/S - M_{fz}\,y/I_{Gz}$ aux deux fibres extrêmes.

:::: calcul Contraintes dans le tirant excentré
- [3] Contrainte en flexion composée :

  $$\sigma(y) = \frac{N}{S} - \frac{M_{fz}\,y}{I_{Gz}}$$

- [4] $S = 20 \times 60 = 1\,200$ mm², $I_{Gz} = 360\,000$ mm⁴, $N/S = 24\,000/1\,200 = 20$ MPa et $M_{fz} = -24\,000 \times 10 = -240\,000$ N·mm.
- [4] La fonction $\sigma(y) = 20 + 240\,000\,y/360\,000 = 20 + 0{,}667\,y$ est affine.
- [4] En haut, $y = 30$ mm : $20 + 20 = 40$ MPa. En bas, $y = -30$ mm : $20 - 20 = 0$ MPa.
- [1] Résultat :

  $$\sigma_{\text{haut}} = 40 \text{ MPa} \qquad \sigma_{\text{bas}} = 0 \text{ MPa} \qquad \frac{e}{h} = \frac{1}{6}$$

::::

**Conclusion.** $S = 1\,200$ mm², $I_{Gz} = 360\,000$ mm⁴, $N/S = 20$ MPa ; 40 MPa en haut et 0 MPa en bas : avec $e = h/6$, la contrainte maximale double.

:::

```python run
WIDTH = 20.0      # mm, along z
HEIGHT = 60.0     # mm, along y
FORCE = 24_000.0  # N, tension
OFFSET = 10.0     # mm above G


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = WIDTH * HEIGHT
inertia = WIDTH * HEIGHT ** 3 / 12
moment = -FORCE * OFFSET


def sigma(y):
    return FORCE / area - moment * y / inertia + 0.0


print(f"S = {fr(area)} mm², I_Gz = {fr(inertia)} mm⁴")
print(f"N/S = {fr(FORCE / area)} MPa")
top, bottom = sigma(HEIGHT / 2), sigma(-HEIGHT / 2)
print(f"haut : {fr(top)} MPa, bas : {fr(bottom)} MPa")
print(f"e/h = {fr(OFFSET / HEIGHT, 3)} (1/6 = {fr(1 / 6, 3)})")
```

![Exercice 1 : graphe exact de σ(y) = 20 + 0,667 y MPa dans le tirant 20 × 60 mm tiré par N = 24 kN à e = 10 mm au-dessus de G, y de −30 à 30 mm ; traction seule 20 MPa en tirets ; 40 MPa en haut, 0 MPa en bas](img/fco-tirant.svg)

**Sur le graphe.**

- **Tirets verts.** La traction seule donnerait 20 MPa partout.
- **Droite bleue.** Avec l'excentrement, la contrainte va de 0 en bas à 40 MPa en haut : elle a doublé sur la fibre du haut.
- **Interprétation.** Un petit défaut d'alignement, $h/6$, suffit à doubler la contrainte maximale ; on soigne l'alignement des chapes.

## Exercice 2 — Le bâti en C d'une presse d'atelier

**Difficulté : 2/5**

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
- [3] La partie haute du bâti (II) reçoit, par le coulisseau, l'action de la pièce : $+F\,\vec{x}$ au point $P$ de l'axe de la presse. On a $\overrightarrow{GP} = a\,\vec{x} + e\,\vec{y}$, où $a$ est la hauteur de $P$ au-dessus de la coupure.
- [4] Moment en $G$ : $\overrightarrow{GP} \wedge F\,\vec{x} = e\,F\,(\vec{y} \wedge \vec{x}) = -e\,F\,\vec{z}$, car $\vec{x} \wedge \vec{x} = \vec{0}$.
- [4] Donc $N = F$ (traction) et $M_{fz} = -F\,e$.
- [3] La contrainte s'écrit, en remplaçant $M_{fz}$ :

  $$\sigma = \frac{F}{S} + \frac{F\,e\,y}{I_{Gz}}$$

- [3] Axe neutre, par la formule du cours, et effort maximal, tiré de $F\,(1/S + e/W_{el}) \leq R_{pe}$ :

  $$y_0 = \frac{N\,I_{Gz}}{S\,M_{fz}} \qquad F \leq \frac{R_{pe}}{1/S + e/W_{el}}$$

- [2] $M_{fz} = -30\,000 \times 200 = -6 \times 10^6$ N·mm. Aux bords, $y = \pm 60$ mm : $F/S = 30\,000/4\,800 = 6{,}25$ MPa et $F\,e\,v/I_{Gz} = 6 \times 10^6 \times 60/(5{,}76 \times 10^6) = 62{,}5$ MPa.
- [2] Côté presse, $\sigma = 6{,}25 + 62{,}5 = 68{,}75$ MPa ; côté dos, $\sigma = 6{,}25 - 62{,}5 = -56{,}25$ MPa.
- [2] Axe neutre :

  $$y_0 = \frac{30\,000 \times 5{,}76 \times 10^6}{4\,800 \times (-6 \times 10^6)} = -6 \text{ mm}$$

- [2] Effort maximal : $1/4\,800 + 200/96\,000 \approx 2{,}083 \times 10^{-4} + 2{,}083 \times 10^{-3} \approx 2{,}292 \times 10^{-3}$ mm⁻², et $78{,}33/(2{,}292 \times 10^{-3}) \approx 34\,182$ N.
- [1] Résultat :

  $$\sigma_{\max} = 68{,}75 \text{ MPa} \qquad y_0 = -6 \text{ mm} \qquad F_{\max} \approx 34{,}2 \text{ kN}$$

::::

**Conclusion.** La colonne est en traction ($N = 30$ kN) et en flexion ($M_{fz} = -6$ kN·m) ; $\sigma_{\max} = 68{,}75$ MPa côté presse, sous $R_{pe} \approx 78{,}3$ MPa.

L'axe neutre est à 6 mm de $G$, côté dos. L'effort normal fait 9 % de la contrainte. La presse peut serrer jusqu'à 34,2 kN.

:::

```python run
FORCE = 30000.0          # N, clamping force
ECCENTRICITY = 200.0     # mm, from G to the press axis
WIDTH, HEIGHT = 40.0, 120.0   # mm
RPE = 235 / 3            # MPa, S235 steel, safety factor 3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = WIDTH * HEIGHT                       # mm2
inertia_z = WIDTH * HEIGHT ** 3 / 12        # mm4
modulus = inertia_z / (HEIGHT / 2)          # mm3
normal_force = FORCE                        # N, tension
bending_z = -FORCE * ECCENTRICITY           # N.mm
sigma_normal = normal_force / area
sigma_bending = abs(bending_z) / modulus
sigma_press_side = sigma_normal + sigma_bending
sigma_back_side = sigma_normal - sigma_bending
y_neutral = normal_force * inertia_z / (area * bending_z)
force_max = RPE / (1 / area + ECCENTRICITY / modulus)
print(f"N/S = {fr(sigma_normal, 2)} MPa")
print(f"flexion = {fr(sigma_bending, 2)} MPa")
print(f"côté presse : {fr(sigma_press_side, 2)} MPa")
print(f"côté dos : {fr(sigma_back_side, 2)} MPa")
print(f"axe neutre y0 = {fr(y_neutral)} mm")
print(f"part de N : {fr(100 * sigma_normal / sigma_press_side)} %")
print(f"F max = {fr(force_max / 1000, 1)} kN")
```

![Exercice 2, bâti en C d'une presse d'atelier : à gauche, le bâti (schéma), le coulisseau et la pièce dans l'axe situé à e = 200 mm du centre de gravité G de la colonne, les deux efforts F = 30 kN ouvrent le C ; coupure A-A de la colonne ; à droite, graphe exact de σ = F/S + F e y / I_Gz sur la section 40 × 120 mm, y vers l'axe de la presse : 68,75 MPa côté presse (y = 60 mm), −56,25 MPa côté dos (y = −60 mm), axe neutre en y = −6 mm ; tirets rouges : Rpe = 78,3 MPa](img/fco-ex1-presse.svg)

**Sur le graphe.**

- **Schéma du bâti.** Les deux efforts $F$, sur le coulisseau et sur la table, tendent à ouvrir le C : la colonne est tendue et fléchie.
- **Droite bleue.** De $-56{,}25$ MPa au dos à 68,75 MPa côté presse : la fibre intérieure du C est la plus tendue.
- **Point vert.** L'axe neutre, 6 mm derrière $G$.
- **Interprétation.** La colonne travaille à 88 % de $R_{pe}$ ; c'est le bras de levier $e$ qui fait presque toute la contrainte.

## Exercice 3 — Le bras poussé à la main

**Difficulté : 3/5**

Pour faire tourner le bras de la potence, l'opérateur pousse la charge. On modélise sa poussée par un effort horizontal au bout du bras, suivant $\vec{z}$ : $H = 5$ % de $F$, soit $H \approx 245$ N.

Le bras est un IPE 180 de $L = 2$ m encastré en $A$, avec $\vec{x}$ le long du bras, $\vec{y}$ vers le haut et $\vec{z}$ vers le lecteur. Catalogue Stad : $h = 180$ mm, $b = 91$ mm, $I_{Gz} = 1\,317$ cm⁴, $I_{Gy} = 101$ cm⁴. Acier S235, $s = 3$.

1. Écrire $M_{fz}$ et $M_{fy}$ à l'encastrement.
2. Calculer la contrainte aux quatre bouts des semelles. Le bras est-il admis ?
3. Calculer l'inclinaison de l'axe neutre et la comparer à celle de la charge.
4. Quel effort latéral maximal le bras supporte-t-il ?

**Solution**

1. **Moments.** $M_{fz} = -F\,L = -9\,810$ N·m et $M_{fy} = -H\,L \approx -490{,}5$ N·m.
2. **Contraintes.** $\sigma = \pm 67{,}0 \pm 22{,}1$ MPa : 89,1 MPa au coin le plus tendu, $> 78{,}3$ MPa : le bras est **refusé** pour cette poussée.
3. **Axe neutre.** La charge s'incline de 2,9° seulement, mais l'axe neutre de $\beta \approx 33{,}1°$.
4. **Effort maximal.** $H_{\max} \approx 125$ N, environ 2,6 % de $F$.

::: demonstration

**Données.** $F = 4\,905$ N, $H = 0{,}05\,F = 245{,}25$ N, $L = 2\,000$ mm ; $I_{Gz} = 1\,317 \times 10^4$ mm⁴, $v_y = 90$ mm ; $I_{Gy} = 101 \times 10^4$ mm⁴, $v_z = 45{,}5$ mm ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** $M_{fz}$, $M_{fy}$, $\sigma_{\max}$, $\beta$ et $H_{\max}$.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne les deux moments, la formule de la flexion déviée donne les contraintes aux coins, puis on isole $H$ dans la condition de résistance.

:::: calcul Bras IPE 180 en flexion déviée
- [3] À l'encastrement, la partie II est tout le bras ; elle reçoit $-F\,\vec{y} + H\,\vec{z}$ en $B$, avec $\overrightarrow{AB} = L\,\vec{x}$.
- [4] Moment en $A$ : $L\,\vec{x} \wedge (-F\,\vec{y} + H\,\vec{z}) = -F\,L\,\vec{z} - H\,L\,\vec{y}$, car $\vec{x} \wedge \vec{y} = \vec{z}$ et $\vec{x} \wedge \vec{z} = -\vec{y}$.
- [4] Donc $M_{fz} = -F\,L$ et $M_{fy} = -H\,L$.
- [3] On remplace dans la formule de la flexion déviée, avec $N = 0$ :

  $$\sigma = \frac{F\,L\,y}{I_{Gz}} - \frac{H\,L\,z}{I_{Gy}}$$

- [3] Inclinaison de l'axe neutre, avec $\tan\alpha = M_{fy}/M_{fz} = H/F$ :

  $$\tan\beta = \frac{I_{Gz}}{I_{Gy}}\,\tan\alpha$$

- [3] Effort latéral maximal : on isole $H$ dans la condition au coin le plus chargé, en divisant par $L\,v_z/I_{Gy}$, positif :

  $$H \leq \left(R_{pe} - \frac{F\,L\,v_y}{I_{Gz}}\right)\frac{I_{Gy}}{L\,v_z}$$

- [4] Les deux termes sont maximaux en valeur absolue aux bouts des semelles, $y = \pm 90$ mm et $z = \pm 45{,}5$ mm.
- [2] $F\,L = 9{,}81 \times 10^6$ N·mm et $H\,L = 490\,500$ N·mm. Premier terme : $9{,}81 \times 10^6 \times 90/(1\,317 \times 10^4) \approx 67{,}04$ MPa ; second : $490\,500 \times 45{,}5/(101 \times 10^4) \approx 22{,}10$ MPa.
- [2] Coin haut, côté opposé à la poussée ($y = 90$, $z = -45{,}5$) : $\sigma = 67{,}04 + 22{,}10 \approx 89{,}1$ MPa ; coin opposé : $-89{,}1$ MPa ; les deux autres : $\pm 44{,}9$ MPa.
- [2] La charge est inclinée de $\tan\alpha = 0{,}05$, et l'axe neutre de :

  $$\tan\beta = \frac{1\,317}{101} \times 0{,}05 \approx 0{,}652$$

- [4] La calculatrice donne $\alpha = \arctan 0{,}05 \approx 2{,}9°$ et $\beta = \arctan 0{,}652 \approx 33{,}1°$.
- [2] Effort latéral maximal :

  $$H \leq \frac{(78{,}33 - 67{,}04) \times 101 \times 10^4}{2\,000 \times 45{,}5}$$

- [1] Résultat :

  $$\sigma_{\max} \approx 89{,}1 \text{ MPa} \qquad \beta \approx 33{,}1° \qquad H_{\max} \approx 125 \text{ N}$$

::::

**Conclusion.** Avec $H = 245$ N, $\sigma_{\max} \approx 89{,}1$ MPa dépasse $R_{pe} \approx 78{,}3$ MPa : le bras IPE 180 est refusé pour une poussée de 5 % de la charge. L'axe neutre tourne de 33,1° pour une charge inclinée de 2,9°. L'effort latéral admissible est d'environ 125 N.

:::

```python run
import math

MASS = 500.0             # kg, hoisted load
GRAVITY = 9.81           # m/s2
PUSH_RATIO = 0.05        # operator push, as a fraction of F
ARM = 2000.0             # mm
I_STRONG = 1317e4        # mm4, IGz of the IPE 180 (Stad)
I_WEAK = 101e4           # mm4, IGy of the IPE 180 (Stad)
HALF_H, HALF_B = 90.0, 45.5   # mm, v_y and v_z
RPE = 235 / 3            # MPa, S235 steel, safety factor 3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


load = MASS * GRAVITY                    # N
push = PUSH_RATIO * load                 # N
sigma_strong = load * ARM * HALF_H / I_STRONG
sigma_weak = push * ARM * HALF_B / I_WEAK
tan_alpha = push / load
alpha = math.degrees(math.atan(tan_alpha))
beta = math.degrees(math.atan(I_STRONG / I_WEAK * tan_alpha))
push_max = (RPE - sigma_strong) * I_WEAK / (ARM * HALF_B)
print(f"flexion autour de z : {fr(sigma_strong, 2)} MPa")
print(f"flexion autour de y : {fr(sigma_weak, 2)} MPa")
print(f"coin le plus tendu : {fr(sigma_strong + sigma_weak, 1)} MPa")
print(f"autres coins : ±{fr(sigma_strong - sigma_weak, 1)} MPa")
print(f"α = {fr(alpha, 1)}°, β = {fr(beta, 1)}°")
share = 100 * push_max / load
print(f"H max = {fr(push_max)} N, soit {fr(share, 1)} % de F")
```

![Exercice 3, bras IPE 180 poussé sur le côté : section d'encastrement vue suivant x (z vers la droite, y vers le haut, x s'enfonce dans la feuille), à l'échelle (congés non dessinés) ; F = 4 905 N vers le bas et H = 245 N suivant z donnent M_fz = −9 810 N·m et M_fy = −490,5 N·m ; l'axe neutre passe par G et fait β = 33,1° avec z ; contraintes aux bouts des semelles : 89,1 MPa (haut gauche), 44,9 MPa (haut droite), −44,9 MPa (bas gauche), −89,1 MPa (bas droite)](img/fco-ex2-ipe.svg)

**Sur le schéma.**

- **Flèches orange.** La charge et la poussée, dans la même vue que la section : la résultante n'est inclinée que de 2,9°.
- **Tirets verts.** L'axe neutre, incliné de 33,1° : il tourne vers l'axe faible $\vec{y}$.
- **Coins.** 89,1 MPa en haut à gauche, $-89{,}1$ MPa en bas à droite, $\pm 44{,}9$ MPa sur les deux autres.
- **Interprétation.** L'IPE est 13 fois moins raide autour de $\vec{y}$ : une petite poussée suffit à dépasser $R_{pe}$. On limite la poussée, ou l'on choisit un profilé à semelles plus larges.

## Exercice 4 — Le pilier en maçonnerie et son noyau central

**Difficulté : 3/5**

**Énoncé.** Un pilier en maçonnerie de section carrée 300 × 300 mm porte une poutre qui lui transmet un effort de compression $N = -150$ kN. L'appui de la poutre est décalé de $e$ suivant $\vec{y}$ par rapport à $G$ : $M_{fz} = -N\,e$. La maçonnerie ne supporte pas la traction.

1. Exprimer la contrainte sur la face opposée à l'appui ($y = -150$ mm) en fonction de $e$.
2. Jusqu'à quel excentrement $e$ toute la section reste-t-elle comprimée ?
3. Pour $e = 75$ mm, calculer les contraintes extrêmes et situer l'axe neutre. Quelle largeur de la section est tendue ?

**Solution**

1. **Fonction.** $\sigma(-150) = N/S + N\,e \times 150/I_{Gz} = -1{,}667\,(1 - 6\,e/300)$ MPa, une fonction affine de $e$.
2. **Noyau central.** Elle s'annule pour $e = h/6 = 50$ mm : au-delà, la face opposée se met en traction.
3. **$e = 75$ mm.** $-4{,}167$ MPa côté appui, $+0{,}833$ MPa sur la face opposée ; axe neutre à 100 mm de $G$, côté opposé : une bande de 50 mm est tendue.

::: demonstration

**Données.** Carré $h = 300$ mm ; $S = 90\,000$ mm² ; $I_{Gz} = 300^4/12 = 6{,}75 \times 10^8$ mm⁴ ; $W_{el} = 4{,}5 \times 10^6$ mm³ ; $N = -150\,000$ N ; $M_{fz} = -N\,e = 150\,000\,e$.

**On cherche.** La fonction $\sigma(-150)$ de $e$, l'excentrement limite et, pour $e = 75$ mm, les contraintes et l'axe neutre.

**Raisonnement.** Démonstration directe : on écrit la flexion composée sur la face opposée, on cherche quand elle s'annule, puis on applique la formule de l'axe neutre.

:::: calcul Excentrement limite d'un pilier carré
- [3] Sur la face opposée, $y = -h/2$ :

  $$\sigma\left(-\frac{h}{2}\right) = \frac{N}{S} + \frac{M_{fz}\,h/2}{I_{Gz}} = \frac{N}{S} - \frac{N\,e}{W_{el}}$$

- [4] Avec $W_{el} = S\,h/6$ pour un rectangle : $\sigma(-h/2) = (N/S)\,(1 - 6\,e/h)$, nulle pour $e = h/6$.
- [3] L'axe neutre est à la cote $y_0 = N\,I_{Gz}/(S\,M_{fz})$.
- [2] Ici $N/S = -150\,000/90\,000 \approx -1{,}667$ MPa et $h/6 = 50$ mm.
- [4] Pour $e = 75$ mm, $M_{fz} = 11{,}25 \times 10^6$ N·mm et $M_{fz}/W_{el} = 2{,}5$ MPa : côté appui $-1{,}667 - 2{,}5 \approx -4{,}167$ MPa, face opposée $-1{,}667 + 2{,}5 \approx 0{,}833$ MPa.
- [2] Axe neutre :

  $$y_0 = \frac{-150\,000 \times 6{,}75 \times 10^8}{90\,000 \times 11{,}25 \times 10^6} = -100 \text{ mm}$$

- [4] La zone tendue va de $y = -150$ à $y = -100$ mm : 50 mm de large.
- [1] Résultat :

  $$e_{\lim} = 50 \text{ mm} \qquad \sigma(-150) \approx +0{,}833 \text{ MPa pour } e = 75 \text{ mm}$$

::::

**Conclusion.** La section reste entièrement comprimée tant que $e \leq 50$ mm ; pour $e = 75$ mm, $-4{,}167$ et $+0{,}833$ MPa, axe neutre en $y = -100$ mm et une bande tendue de 50 mm.

En réalité, cette bande se fissure. La section qui travaille devient plus petite, et la compression réelle dépasse $4{,}167$ MPa. Le calcul élastique sert donc à dire « refusé », pas à donner la contrainte après fissuration.

:::

```python run
SIDE = 300.0         # mm
NORMAL = -150_000.0  # N, compression
OFFSETS = (0.0, 25.0, 50.0, 75.0, 100.0)   # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = SIDE ** 2
inertia = SIDE ** 4 / 12
half = SIDE / 2
print(f"N/S = {fr(NORMAL / area, 3)} MPa, e lim = h/6 = {fr(SIDE / 6)} mm")
for e in OFFSETS:
    moment = -NORMAL * e
    near = NORMAL / area - moment * half / inertia
    far = NORMAL / area + moment * half / inertia + 0.0
    print(f"e = {fr(e)} mm : côté appui {fr(near, 3)} MPa,"
          f" face opposée {fr(far, 3)} MPa")
moment = -NORMAL * 75.0
y_neutral = NORMAL * inertia / (area * moment)
print(f"axe neutre pour e = 75 mm : y0 = {fr(y_neutral)} mm")
```

![Exercice 4 : graphe exact des contraintes extrêmes du pilier 300 × 300 sous N = −150 kN en fonction de l'excentrement e, de 0 à 100 mm ; côté appui (rouge) σ = −1,667 (1 + 6 e / 300) MPa, de −1,667 à −5 ; face opposée (bleu) σ = −1,667 (1 − 6 e / 300) MPa, nulle en e = 50 mm (noyau central), +0,833 MPa en e = 75 mm](img/fco-pilier.svg)

**Sur le graphe.**

- **Droite bleue.** La face opposée est comprimée tant que $e < 50$ mm, puis passe en traction : $+0{,}833$ MPa pour $e = 75$ mm.
- **Droite rouge.** Le côté de l'appui est de plus en plus comprimé : $-4{,}167$ MPa pour $e = 75$ mm.
- **Point violet.** $e = h/6 = 50$ mm, la limite du noyau central.
- **Interprétation.** Pour un matériau qui ne tient pas la traction, on garde la charge dans le tiers central de la section.

## Exercice 5 — La panne d'un toit en pente et sa lierne

**Difficulté : 4/5**

**Énoncé.** Une panne de toiture en IPE 120 franchit $L = 4$ m entre deux fermes, sur appuis simples. Elle porte la couverture et la neige : $q = 1{,}5$ kN/m vertical, poids propre compris. La panne est posée perpendiculaire au versant, qui fait $\alpha = 20°$ avec l'horizontale : son âme suit la normale au toit ($\vec{y}$), ses semelles suivent la pente ($\vec{z}$).

Catalogue Stad : $W_{el,z} = 52{,}96$ cm³ et $W_{el,y} = 8{,}65$ cm³. Acier S235 avec $s = 1{,}5$, soit $R_{pe} \approx 156{,}7$ MPa.

1. Sur un toit plat, que vaudrait la contrainte maximale ?
2. Décomposer $q$ suivant $\vec{y}$ et $\vec{z}$, calculer $M_{fz}$ et $M_{fy}$ à mi-portée, puis $\sigma_{\max}$. La panne est-elle admise ?
3. On ajoute une lierne à mi-portée : un tirant qui tient la panne dans la pente, donc un appui suivant $\vec{z}$ seulement. Recalculer $\sigma_{\max}$.
4. Sans lierne, jusqu'à quelle pente la panne est-elle admise ?

**Solution**

1. **Toit plat.** $|M_{fz}| = q\,L^2/8 = 3$ kN·m et $\sigma = 3 \times 10^6/52\,960 \approx 56{,}6$ MPa : la panne est très large.
2. **Pente de 20°.** $q_y = q\cos\alpha \approx 1{,}410$ kN/m et $q_z = q\sin\alpha \approx 0{,}513$ kN/m ; $|M_{fz}| \approx 2{,}819$ kN·m et $|M_{fy}| \approx 1{,}026$ kN·m ; $\sigma_{\max} \approx 53{,}2 + 118{,}6 \approx 171{,}9$ MPa $> R_{pe}$ : la panne est refusée.
3. **Avec lierne.** Dans la pente, la panne devient une poutre continue sur deux travées de 2 m : $|M_{fy}| = q_z\,(L/2)^2/8 \approx 0{,}256$ kN·m, à mi-portée, là où $M_{fz}$ est maximal. $\sigma_{\max} \approx 53{,}2 + 29{,}7 \approx 82{,}9$ MPa : elle est admise.
4. **Pente limite.** $\sigma_{\max}(\alpha) = (q\,L^2/8)\,(\cos\alpha/W_{el,z} + \sin\alpha/W_{el,y})$ atteint $R_{pe}$ pour $\alpha \approx 17{,}2°$.

::: demonstration

**Données.** $q = 1{,}5$ N/mm ; $L = 4\,000$ mm ; $\alpha = 20°$ ; $W_{el,z} = 52\,960$ mm³ ; $W_{el,y} = 8\,650$ mm³ ; $R_{pe} = 235/1{,}5 \approx 156{,}7$ MPa ; $N = 0$.

**On cherche.** $\sigma_{\max}$ sans et avec lierne, puis l'angle $\alpha$ pour lequel $\sigma_{\max} = R_{pe}$.

**Raisonnement.** Démonstration directe : on projette la charge sur les axes de la section, on calcule les deux moments à mi-portée, puis on additionne les contraintes au coin le plus sollicité.

:::: calcul Panne en flexion déviée
- [3] Une poutre sur deux appuis sous charge répartie $p$ a un moment maximal $p\,L^2/8$ à mi-portée. On projette $q$ sur $\vec{y}$, puis sur $\vec{z}$ :

  $$|M_{fz}| = \frac{q\cos\alpha\,L^2}{8} \qquad |M_{fy}| = \frac{q\sin\alpha\,L^2}{8}$$

- [3] Au coin le plus sollicité, avec $N = 0$ :

  $$\sigma_{\max} = \frac{|M_{fz}|}{W_{el,z}} + \frac{|M_{fy}|}{W_{el,y}}$$

- [2] Moments à mi-portée, sans lierne :

  $$|M_{fz}| = \frac{1{,}5 \times 0{,}939\,7 \times 4\,000^2}{8} \approx 2{,}819 \times 10^6 \text{ N·mm}$$

- [4] De même, $|M_{fy}| = 1{,}5 \times 0{,}342\,0 \times 4\,000^2/8 \approx 1{,}026 \times 10^6$ N·mm.
- [2] Contrainte sans lierne :

  $$\sigma_{\max} = \frac{2{,}819 \times 10^6}{52\,960} + \frac{1{,}026 \times 10^6}{8\,650} \approx 53{,}23 + 118{,}62$$

- [4] Soit $\sigma_{\max} \approx 171{,}85$ MPa, plus que $R_{pe} \approx 156{,}7$ MPa.
- [4] Avec la lierne, deux travées de 2 m suivant $\vec{z}$ : le moment sur l'appui central vaut $q\sin\alpha\,(L/2)^2/8 \approx 0{,}256\,5 \times 10^6$ N·mm, soit $29{,}65$ MPa, et $\sigma_{\max} \approx 53{,}23 + 29{,}65 \approx 82{,}89$ MPa.
- [4] Sans lierne, $\sigma_{\max}(\alpha)$ croît de 56,6 MPa à 0° jusqu'à $R_{pe}$ pour $\alpha \approx 17{,}2°$, trouvé par dichotomie.
- [1] Résultat :

  $$\sigma_{\max} \approx 171{,}9 \text{ MPa sans lierne} \qquad \sigma_{\max} \approx 82{,}9 \text{ MPa avec lierne}$$

::::

**Conclusion.** Sur un toit plat, l'IPE 120 travaille à 56,6 MPa. À 20° de pente, la composante dans la pente ne fait que 34 % de la charge. Elle donne pourtant 118,6 MPa sur l'axe faible : 171,9 MPa en tout, au-dessus de $R_{pe} \approx 156{,}7$ MPa.

Une lierne à mi-portée ramène la contrainte à 82,9 MPa. Sans lierne, la panne n'est admise que jusqu'à 17,2° de pente.

:::

```python run
import math

LOAD = 1.5             # N/mm, vertical (kN/m)
SPAN = 4000.0          # mm
SLOPE_DEG = 20.0       # degrees
W_STRONG = 52.96e3     # mm3, Wel,z of the IPE 120 (Stad)
W_WEAK = 8.65e3        # mm3, Wel,y of the IPE 120 (Stad)
YIELD = 235.0          # MPa, S235
SAFETY = 1.5
BISECTION_STEPS = 60


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def stresses(slope_deg, tie=False):
    angle = math.radians(slope_deg)
    m_strong = LOAD * math.cos(angle) * SPAN ** 2 / 8
    weak_span = SPAN / 2 if tie else SPAN
    m_weak = LOAD * math.sin(angle) * weak_span ** 2 / 8
    return m_strong / W_STRONG, m_weak / W_WEAK


allowed = YIELD / SAFETY
print(f"R_pe = {fr(allowed, 1)} MPa")
print(f"toit plat : {fr(sum(stresses(0.0)), 1)} MPa")
strong, weak = stresses(SLOPE_DEG)
print(f"20° sans lierne : {fr(strong, 2)} + {fr(weak, 2)}"
      f" = {fr(strong + weak, 1)} MPa")
strong, weak = stresses(SLOPE_DEG, tie=True)
print(f"20° avec lierne : {fr(strong, 2)} + {fr(weak, 2)}"
      f" = {fr(strong + weak, 1)} MPa")
low, high = 0.0, 30.0
for _ in range(BISECTION_STEPS):
    middle = (low + high) / 2
    if sum(stresses(middle)) < allowed:
        low = middle
    else:
        high = middle
print(f"pente limite sans lierne : {fr(low, 1)}°")
```

![Exercice 5 : graphe exact de la contrainte maximale de la panne IPE 120 (L = 4 m, q = 1,5 kN/m) en fonction de la pente α, de 0 à 30° ; sans lierne (rouge), de 56,6 MPa à 0° à 171,9 MPa à 20° ; avec lierne à mi-portée (bleu), 82,9 MPa à 20° ; R_pe = 156,7 MPa en tirets, croisée sans lierne à α = 17,2°](img/fco-panne.svg)

**Sur le graphe.**

- **Courbe rouge.** Sans lierne, la contrainte monte vite avec la pente : l'axe faible de l'IPE prend la composante $q\sin\alpha$.
- **Point violet.** Elle croise $R_{pe}$ à 17,2° ; à 20°, 171,9 MPa.
- **Courbe bleue.** Avec la lierne, le moment dans la pente est divisé par 4 : 82,9 MPa à 20°.
- **Interprétation.** Sur un toit en pente, on pose des liernes plutôt que de grossir les pannes : c'est l'axe faible qu'il faut tenir.

## Exercice 6 — Le poteau quand le bras tourne

**Difficulté : 4/5**

La potence est pivotante : le bras peut faire n'importe quel angle $\theta$ avec $\vec{y}$, en tournant de $\vec{y}$ vers $\vec{z}$. On reprend le repère de l'exemple travaillé, $\vec{x}$ vertical vers le haut. On compare les tubes carrés 140 × 140 × 8 et 150 × 150 × 8 du catalogue, en acier S235, avec $s = 3$.

![Exercice 6, montage, vue de dessus à l'échelle : poteau en tube carré au centre O, bras IPE 180 de L = 2 m tourné de l'angle θ autour du poteau (ici θ = 45°), position θ = 0 en pointillé le long de y ; la charge F = 4 905 N, au bout du bras, est dirigée vers le bas (elle s'enfonce dans la feuille) ; y vers la droite, z vers le haut, x vers le lecteur ; en encart, les deux tubes essayés, 140 × 140 × 8 et 150 × 150 × 8](img/fco-montage-ex3.svg)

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

- [4] Donc $N = -F$, $M_{fz} = F\,L\cos\theta$ et $M_{fy} = -F\,L\sin\theta$.
- [3] On remplace dans la formule de la flexion déviée, avec $I_{Gy} = I_{Gz} = I$ :

  $$\sigma(y, z) = -\frac{F}{S} - \frac{F\,L}{I}\,(y\cos\theta + z\sin\theta)$$

- [4] Pour $0 \leq \theta \leq 90°$, $\cos\theta \geq 0$ et $\sin\theta \geq 0$ : la parenthèse est la plus grande au coin $y = z = v$, côté bras.
- [3] Au coin le plus comprimé, la valeur absolue de la contrainte est donc la fonction :

  $$|\sigma|_{\max}(\theta) = \frac{F}{S} + \frac{F\,L\,v}{I}\,(\cos\theta + \sin\theta)$$

- [4] Formule d'addition : $\sin(\theta + 45°) = \sin\theta\cos 45° + \cos\theta\sin 45° = (\sin\theta + \cos\theta)/\sqrt{2}$, donc $\cos\theta + \sin\theta = \sqrt{2}\,\sin(\theta + 45°)$.
- [4] Un sinus vaut au plus 1, atteint pour $\theta + 45° = 90°$ : le maximum est $\sqrt{2}$, en $\theta = 45°$.
- [2] Tube 140 : $F/S \approx 1{,}179$ MPa et $F\,L\,v/I = 9{,}81 \times 10^6 \times 70/(1\,200 \times 10^4) \approx 57{,}23$ MPa, d'où, à 45° :

  $$|\sigma|_{\max} = 1{,}179 + 57{,}23 \times \sqrt{2} \approx 82{,}1 \text{ MPa}$$

- [2] Angles où le tube 140 dépasse $R_{pe}$ : on résout $1{,}179 + 57{,}23\,\sqrt{2}\,\sin(\theta + 45°) = 78{,}33$, soit $\sin(\theta + 45°) \approx 0{,}953\,3$.
- [4] La calculatrice donne $\theta + 45° \approx 72{,}4°$ ou $180° - 72{,}4° = 107{,}6°$, d'où $\theta \approx 27{,}4°$ ou $\theta \approx 62{,}6°$.
- [2] Tube 150 : $F/S \approx 1{,}095$ MPa et $F\,L\,v/I = 9{,}81 \times 10^6 \times 75/(1\,490 \times 10^4) \approx 49{,}38$ MPa, d'où, à 45° :

  $$|\sigma|_{\max} = 1{,}095 + 49{,}38 \times \sqrt{2} \approx 70{,}9 \text{ MPa}$$

- [2] Axe neutre du tube 150 à 45° : $\sigma = 0$ donne $y\cos\theta + z\sin\theta = -I/(S\,L) = -1{,}49 \times 10^7/(4\,480 \times 2\,000) \approx -1{,}66$ mm.
- [1] Résultat :

  $$\text{tube 140 : } 82{,}1 \text{ MPa} > 78{,}3 \text{ MPa} \qquad \text{tube 150 : } 70{,}9 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

Au coin opposé, la contrainte de traction vaut $57{,}23\sqrt{2} - 1{,}18 \approx 79{,}7$ MPa pour le tube 140, aussi trop forte, et $68{,}7$ MPa pour le tube 150. La fonction a une période de 90° : les positions dangereuses du tube 140 se répètent autour de 135°, 225° et 315°.

**Conclusion.** Le tube 140 × 140 × 8 atteint 82,1 MPa quand le bras est sur une diagonale. Il dépasse $R_{pe} \approx 78{,}3$ MPa entre 27,4° et 62,6°, et dans les positions symétriques. Le tube 150 × 150 × 8 reste sous 70,9 MPa dans toutes les positions. À 45°, son axe neutre est perpendiculaire au bras, à 1,66 mm de $G$.

:::

```python run
import math

MASS = 500.0             # kg, hoisted load
GRAVITY = 9.81           # m/s2
ARM = 2000.0             # mm
RPE = 235 / 3            # MPa, S235 steel, safety factor 3
PHASE = 45.0             # degrees: cos θ + sin θ = √2 sin(θ + 45°)
# S (mm2), I (mm4), v (mm)
TUBES = {"140 × 140 × 8": (4160.0, 1200e4, 70.0),
         "150 × 150 × 8": (4480.0, 1490e4, 75.0)}


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


load = MASS * GRAVITY    # N
for name, (area, inertia, half_side) in TUBES.items():
    sigma_normal = load / area
    sigma_bending = load * ARM * half_side / inertia
    sigma_at_0 = sigma_normal + sigma_bending
    sigma_at_45 = sigma_normal + sigma_bending * math.sqrt(2)
    print(f"tube {name} : {fr(sigma_at_0, 1)} MPa à 0°,"
          f" {fr(sigma_at_45, 1)} MPa à 45°")
    if sigma_at_45 > RPE:
        sine = (RPE - sigma_normal) / (sigma_bending * math.sqrt(2))
        angle = math.degrees(math.asin(sine))          # θ + 45°
        theta_low = angle - PHASE
        theta_high = 180 - angle - PHASE
        print(f"  dépasse Rpe entre {fr(theta_low, 1)}°"
              f" et {fr(theta_high, 1)}°")
area, inertia, half_side = TUBES["150 × 150 × 8"]
neutral_offset = inertia / (area * ARM)
print(f"axe neutre à {fr(neutral_offset, 2)} mm de G")
```

![Exercice 6, contrainte maximale de compression dans le poteau en fonction de l'angle θ du bras, graphe exact |σ| max = F/S + (F L v / I)(|cos θ| + |sin θ|) pour θ de 0 à 180° : tube 140 × 140 × 8 en violet (58,4 MPa à 0°, 82,1 MPa à 45° et 135°), tube 150 × 150 × 8 en bleu (50,5 MPa à 0°, 70,9 MPa à 45°) ; tirets rouges : Rpe = 78,3 MPa ; le tube 140 dépasse Rpe entre 27,4° et 62,6° (et de 117,4° à 152,6°)](img/fco-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe violette.** Le tube 140 part de 58,4 MPa à 0° et monte à 82,1 MPa sur la diagonale : il passe au-dessus de $R_{pe}$ entre 27,4° et 62,6°.
- **Courbe bleue.** Le tube 150 culmine à 70,9 MPa : il reste sous $R_{pe}$ pour tous les angles.
- **Creux à 0°, 90° et 180°.** Le bras est alors dans l'axe $\vec{y}$ ou $\vec{z}$ : on retrouve la flexion droite, la position la plus favorable.
- **Interprétation.** Une seule vérification à $\theta = 0$ aurait accepté le tube 140 ; c'est la flexion déviée qui impose le tube 150.

**Décision : on retient pour le poteau un tube carré 150 × 150 × 8 en acier S235. Dans la position la plus défavorable du bras, il travaille à 70,9 MPa pour 78,3 MPa permis, soit 91 %. Il reste à vérifier qu'il ne [flambe](../fil-4-stabilite-energie/flambement.md) pas.**

## Exercice 7 — La colonne en fonte du bâti en C (exercice pivot : dans quel sens couler la section en T)

**Difficulté : 5/5**

**Énoncé.** On reprend la presse de l'exercice 2, mais le fondeur propose un bâti en fonte grise EN-GJL-250 (fonte à graphite en lamelles, 250 MPa de résistance), plus économique en série.

La colonne a une section en T : une table de 120 × 20 mm et une âme de 20 × 100 mm, soit 120 mm de haut suivant $\vec{y}$. L'axe de la presse est à 200 mm de la face intérieure de la colonne.

Comme dans le cours sur les contraintes de flexion, on prend $s = 4$ sur les résistances à la rupture : 62,5 MPa en traction et 210 MPa en compression. On note $y$ la position mesurée depuis $G$ vers l'axe de la presse.

Deux sens de coulée sont possibles : **A**, table côté presse ; **B**, âme côté presse.

1. Situer $G$, calculer $S$ et $I_{Gz}$.
2. Pour chaque sens, donner l'excentrement $e$ de l'axe de la presse par rapport à $G$, puis les contraintes sur les deux faces pour $F = 30$ kN.
3. Pour chaque sens, quel effort de serrage maximal la colonne supporte-t-elle ? Quel sens de coulée retenir ?

![Exercice 7 : bâti en C vu de côté, à l'échelle, axe de la presse à 200 mm de la face intérieure de la colonne, F = 30 kN sur le coulisseau et sur la table ; coupure A-A ; en dessous, la section en T (table 120 × 20, âme 20 × 100) dans les deux sens de coulée : A, table côté presse, G à 37,27 mm de la face intérieure, e = 237,27 mm ; B, âme côté presse, G à 82,73 mm de la face intérieure, e = 282,73 mm](img/fco-presse-t.svg)

**Rappel.** [Moments quadratiques](../fil-2-flexion/moments-quadratiques.md) : pour une section composée, $y_G = \sum S_i\,y_i / \sum S_i$, puis le théorème de Huygens $I_{Gz} = \sum (I_{G_i z} + S_i\,d_i^2)$ transporte chaque rectangle sur l'axe commun.

**Rappel.** [Contraintes en flexion](../fil-2-flexion/contraintes-flexion.md) : une fonte résiste environ 3 fois mieux en compression qu'en traction. On vérifie séparément la fibre tendue et la fibre comprimée.

**Solution**

1. **Section.** $S = 4\,400$ mm² ; $G$ est à 82,73 mm du bout de l'âme, donc à 37,27 mm de la face de la table ; $I_{Gz} \approx 5\,673\,939$ mm⁴.
2. **Contraintes à 30 kN.** $F/S \approx 6{,}82$ MPa partout. Sens A : $e = 237{,}27$ mm, $+53{,}6$ MPa sur la face intérieure (table) et $-97{,}0$ MPa au bout de l'âme. Sens B : $e = 282{,}73$ mm, $+130{,}5$ MPa au bout de l'âme, côté presse, et $-48{,}9$ MPa sur la table.
3. **Efforts maximaux.** Sens A : la traction limite à $F \approx 35{,}0$ kN, la compression à 65,0 kN, donc $F_{\max} \approx 35{,}0$ kN. Sens B : $F_{\max} \approx 14{,}4$ kN, la traction limite encore.

**Décision : on coule la colonne table côté presse (sens A). À 30 kN, la fibre tendue travaille à 53,6 MPa sur 62,5 et la fibre comprimée à 97,0 MPa sur 210. Le sens B dépasse la traction admise dès 14,4 kN.**

::: demonstration

**Données.** Table $120 \times 20$ mm ; âme $20 \times 100$ mm ; $F = 30\,000$ N ; 200 mm de l'axe de la presse à la face intérieure ; limites 62,5 MPa en traction et 210 MPa en compression. D'après l'exercice 2, $N = F$ et $M_{fz} = -F\,e$, d'où $\sigma(y) = F/S + F\,e\,y/I_{Gz}$.

**On cherche.** $y_G$, $I_{Gz}$, puis, pour les sens A et B, $e$, les contraintes extrêmes et $F_{\max}$.

**Raisonnement.** Démonstration directe : le barycentre des aires et le théorème de Huygens donnent $G$ et $I_{Gz}$. La formule de la flexion composée donne les contraintes des deux faces. On isole $F$ dans chacune des deux conditions de résistance.

:::: calcul Colonne en fonte de section en T
- [3] Centre de gravité, théorème de Huygens, puis contrainte à la cote $y$ :

  $$y_G = \frac{\sum S_i\,y_i}{\sum S_i} \qquad I_{Gz} = \sum \left(I_{G_i z} + S_i\,d_i^2\right) \qquad \sigma(y) = \frac{F}{S} + \frac{F\,e\,y}{I_{Gz}}$$

- [3] Effort maximal : la face intérieure, à la distance $v$ de $G$, est tendue ; le dos, à la distance $v'$, est comprimé. On note $R_t$ et $R_c$ les deux limites et l'on isole $F$ :

  $$F \leq \frac{R_t}{1/S + e\,v/I_{Gz}} \qquad F \leq \frac{R_c}{e\,v'/I_{Gz} - 1/S}$$

- [2] Depuis le bout de l'âme, l'âme a son centre à 50 mm et la table à 110 mm :

  $$y_G = \frac{2\,000 \times 50 + 2\,400 \times 110}{2\,000 + 2\,400} = \frac{364\,000}{4\,400} \approx 82{,}73 \text{ mm}$$

- [2] Théorème de Huygens, avec $d_{\text{âme}} = 32{,}73$ mm et $d_{\text{table}} = 27{,}27$ mm :

  $$I_{Gz} = \frac{20 \times 100^3}{12} + 2\,000 \times 32{,}73^2 + \frac{120 \times 20^3}{12} + 2\,400 \times 27{,}27^2 \approx 5\,673\,939 \text{ mm}^4$$

- [4] Sens A : $G$ est à 37,27 mm de la face intérieure, donc $e = 200 + 37{,}27 = 237{,}27$ mm et $F\,e \approx 7{,}118 \times 10^6$ N·mm.
- [4] Face intérieure, $y = +37{,}27$ mm : $6{,}82 + 7{,}118 \times 10^6 \times 37{,}27/5\,673\,939 \approx 6{,}82 + 46{,}76 \approx 53{,}58$ MPa, en traction.
- [4] Bout de l'âme, $y = -82{,}73$ mm : $6{,}82 - 103{,}78 \approx -96{,}97$ MPa, en compression.
- [4] Sens B : $e = 200 + 82{,}73 = 282{,}73$ mm ; bout de l'âme côté presse, $y = +82{,}73$ mm : $6{,}82 + 123{,}67 \approx 130{,}48$ MPa ; table, $y = -37{,}27$ mm : $6{,}82 - 55{,}72 \approx -48{,}90$ MPa.
- [4] Sens A : $1/4\,400 + 237{,}27 \times 37{,}27/5\,673\,939 \approx 1{,}786 \times 10^{-3}$ mm⁻², d'où $F \leq 34\,996$ N. En compression, $210/(237{,}27 \times 82{,}73/5\,673\,939 - 1/4\,400) \approx 64\,971$ N.
- [4] Sens B : $1/4\,400 + 282{,}73 \times 82{,}73/5\,673\,939 \approx 4{,}350 \times 10^{-3}$ mm⁻², d'où $F \leq 14\,369$ N.
- [1] Résultat :

  $$F_{\max,A} \approx 35{,}0 \text{ kN} \qquad F_{\max,B} \approx 14{,}4 \text{ kN}$$

::::

**Conclusion.** $G$ est à 37,27 mm de la table et $I_{Gz} \approx 5\,673\,939$ mm⁴. Table côté presse, la colonne supporte 35,0 kN ; à 30 kN, elle travaille à 53,6 MPa en traction et $-97{,}0$ MPa en compression.

Âme côté presse, la fibre tendue est 2,2 fois plus loin de $G$ et l'excentrement augmente : 130,5 MPa à 30 kN, et seulement 14,4 kN admissibles.

:::

```python run
TABLE_WIDTH, TABLE_THICKNESS = 120.0, 20.0   # mm
WEB_THICKNESS, WEB_HEIGHT = 20.0, 100.0      # mm
GAP = 200.0              # mm, from the press axis to the inner face
FORCE = 30_000.0         # N
TENSION_LIMIT = 62.5     # MPa, EN-GJL-250, 250 / 4
COMPRESSION_LIMIT = 210.0  # MPa, 840 / 4


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


web_area = WEB_THICKNESS * WEB_HEIGHT
table_area = TABLE_WIDTH * TABLE_THICKNESS
area = web_area + table_area
web_centre = WEB_HEIGHT / 2
table_centre = WEB_HEIGHT + TABLE_THICKNESS / 2
y_g = (web_area * web_centre + table_area * table_centre) / area
web_inertia = (WEB_THICKNESS * WEB_HEIGHT ** 3 / 12
               + web_area * (y_g - web_centre) ** 2)
table_inertia = (TABLE_WIDTH * TABLE_THICKNESS ** 3 / 12
                 + table_area * (table_centre - y_g) ** 2)
inertia = web_inertia + table_inertia
v_table = WEB_HEIGHT + TABLE_THICKNESS - y_g
v_web = y_g
print(f"S = {fr(area)} mm², yG = {fr(y_g, 2)} mm")
print(f"I_Gz = {fr(inertia)} mm⁴")

for name, v_inner, v_back in (("A, table côté presse", v_table, v_web),
                              ("B, âme côté presse", v_web, v_table)):
    offset = GAP + v_inner
    inner = FORCE / area + FORCE * offset * v_inner / inertia
    back = FORCE / area - FORCE * offset * v_back / inertia
    f_tension = TENSION_LIMIT / (1 / area + offset * v_inner / inertia)
    f_compression = COMPRESSION_LIMIT / (offset * v_back / inertia - 1 / area)
    print(f"{name} : e = {fr(offset, 2)} mm")
    print(f"   à 30 kN : {fr(inner, 1)} MPa et {fr(back, 1)} MPa")
    print(f"   F max : {fr(f_tension / 1000, 1)} kN en traction, "
          f"{fr(f_compression / 1000, 1)} kN en compression")
```

![Exercice 7 : graphe exact de la contrainte de traction maximale de la colonne en fonte, en MPa, en fonction de l'effort de serrage F de 0 à 40 kN ; sens A, table côté presse (bleu) : 1,786 F, 53,6 MPa à 30 kN ; sens B, âme côté presse (rouge) : 4,350 F, 130,5 MPa à 30 kN ; limite en traction 62,5 MPa en tirets, atteinte à 14,4 kN (B) et 35,0 kN (A)](img/fco-presse-graphe.svg)

**Sur le graphe.**

- **Droite rouge.** Âme côté presse, la traction monte 2,4 fois plus vite : la limite est atteinte dès 14,4 kN.
- **Droite bleue.** Table côté presse, 53,6 MPa à 30 kN : la colonne est admise, avec une réserve jusqu'à 35,0 kN.
- **Interprétation.** Dans une fonte, la fibre tendue doit être la plus proche de $G$ : on met la table du T du côté tendu, ici la face intérieure du C.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une barre est tirée et fléchie. La traction seule donne 30 MPa, la flexion seule 50 MPa sur les bords. Quelles sont les contraintes sur les deux bords ?
2. Un poteau rectangulaire de 240 mm de haut est comprimé. De combien l'effort peut-il s'écarter du centre, suivant la hauteur, sans créer de traction ?
3. Un tube carré porte une charge au bout d'un bras qui tourne. Dans quelle position est-il le plus chargé ?
4. En flexion déviée, un coin reçoit −1 MPa de l'effort normal, −40 MPa d'un moment et −20 MPa de l'autre. Quelle est sa contrainte ? Est-il tendu ou comprimé ?
5. Cette question vient du cours sur les contraintes normales. En flexion seule, par quel point passe toujours la ligne sans contrainte ?

**Solution**

1. **80 MPa et −20 MPa.** On ajoute sur un bord, on retranche sur l'autre. À revoir : [La contrainte en flexion composée](#la-contrainte-en-flexion-composee).
2. **40 mm.** On prend la hauteur divisée par 6. À revoir : [Le noyau central](#approfondissement-le-noyau-central).
3. **Quand le bras est sur une diagonale du tube.** Le coin est le point le plus éloigné de l'axe neutre. À revoir : [Quand le bras tourne](#quand-le-bras-tourne-la-flexion-deviee).
4. **−61 MPa : il est comprimé.** Les trois effets ont le même signe, on les ajoute. À revoir : [Le point le plus sollicité](#le-point-le-plus-sollicite).
5. **Par le centre de gravité.** L'effort normal le décale. À revoir : [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md#la-relation-fondamentale-de-la-flexion).

## L'essentiel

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
- Image mentale : deux calques de contraintes que l'on pose l'un sur l'autre et que l'on additionne point par point.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire les sollicitations d'un poteau chargé par un bras | $N = -F$, $M_{fz} = F\,L\cos\theta$, $M_{fy} = -F\,L\sin\theta$ | Exercice 6 |
| Calculer la contrainte en flexion composée | $\sigma = N/S - M_{fz}\,y/I_{Gz}$ | Les formules |
| Situer l'axe neutre | $y_0 = N\,I_{Gz}/(S\,M_{fz})$ | Exemple travaillé |
| Calculer la contrainte en flexion déviée | $\sigma = N/S - M_{fz}\,y/I_{Gz} + M_{fy}\,z/I_{Gy}$ | Les formules |
| Trouver l'inclinaison de l'axe neutre | $\tan\beta = (I_{Gz}/I_{Gy})\tan\alpha$ | Exercice 3 |
| Vérifier une section | $\lvert N\rvert/S + \lvert M_{fz}\rvert/W_{el,z} + \lvert M_{fy}\rvert/W_{el,y} \leq R_{pe}$ | Les formules |
| Éviter toute traction dans un pilier | $e \leq W_{el}/S$ ($h/6$ pour un rectangle) | Approfondissement |
| Trouver la position la plus défavorable d'un bras | $\cos\theta + \sin\theta = \sqrt{2}\sin(\theta + 45°)$ | Exercice 6 |
| Garder toute une section comprimée ou tendue d'un côté | $e \leq h/6$, noyau central | Exercices 1 et 4 |
| Vérifier une panne sur un toit en pente | $q\cos\alpha$ et $q\sin\alpha$, lierne à mi-portée | Exercice 5 |
| Orienter une section en T en fonte sous charge excentrée | fibre tendue du côté de la table, la plus proche de $G$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : flexion et traction (p. 41 à 43), flexion déviée (p. 44 à 47).
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : théorème de superposition (p. 24), et pourquoi il ne vaut plus quand le métal plastifie (p. 77).
- [Tata Steel — Blue Book, tubes carrés EN 10210 (S, I, Wel)](https://tatasteeleurope.com/construction/products/tube/structural-hollow-sections/blue-book/shs/celsius-s460nh) et [Murray Steel Products — tubes carrés finis à chaud](https://murraysteelproducts.com/offers/structural/hot-finished-square-hollow-sections) : dimensions des tubes.
- [Stad — caractéristiques des poutrelles IPE](https://www.stad.fr/types-profils-ipe) : dimensions des profilés.

## Vidéos et liens

- [Vidéo — Bâtisseurs du Futur : flexion composée et noyau central](https://www.youtube.com/watch?v=tz4qfxiIdDQ)
- [Vidéo — Ismail HAOUACH : cours de flexion déviée](https://www.youtube.com/watch?v=no4U7mj6zo8)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
