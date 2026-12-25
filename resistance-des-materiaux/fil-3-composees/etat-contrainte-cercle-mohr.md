---
id: Timmy-RDM-CMP-ECON-001
titre: État de contrainte plan et cercle de Mohr
niveau: avance
classe: BAC+3
tags: [licence, état de contrainte, tenseur des contraintes, contraintes principales, cercle de Mohr, valeurs propres, cisaillement maximal, arbre]
metiers: [Conception mécanique et calcul]
ordre: 3
resume: En un point d'une pièce, la contrainte change selon la coupe que l'on regarde. Ce cours montre comment trois nombres suffisent pour connaître toutes les coupes d'un état plan. Un simple cercle donne alors la plus grande traction, la plus grande compression et le plus grand glissement. On l'applique à l'arbre d'un treuil, à une soudure et à un arbre d'hélice.
---

> **Fil rouge 3 (sollicitations composées et critères)** · **Vient de** : [flexion et torsion des arbres](flexion-torsion-arbres.md), [torsion](../fil-1-bases/torsion.md), [cisaillement](../fil-1-bases/cisaillement.md) · outil mathématique : [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) (valeurs propres d'une matrice symétrique) · **Sert à** : [critères de Tresca et de von Mises](criteres-tresca-von-mises.md), [élasticité en trois dimensions](../fil-6-elements-finis/elasticite-3d.md)

> **Programme officiel** · Licence Mécanique, fiche nationale RNCP38977 (France compétences) · bloc BC06 « Utiliser des concepts théoriques pour résoudre des problèmes d'ingénierie mécanique en industrie ou en bureau d'études » (compétence « Utiliser les notions de champ de force, déplacement, vitesse, déformation et contrainte » : vecteur contrainte, tenseur des contraintes, contraintes principales, cercle de Mohr) ; repère : ressource R4.02 « Dimensionnement des Structures », point « Caractériser et interpréter un état de contraintes et de déformation 1D, 2D, 3D local et valider la tenue mécanique », du programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022)

**À la fin de ce cours, vous saurez :**

- calculer les contraintes sur une coupe inclinée (exercices 2, 4 et 6) ;
- tracer le cercle de Mohr et lire les contraintes principales (exercices 1, 3 et 5) ;
- trouver le cisaillement maximal, sans oublier la troisième contrainte principale (exercices 4 et 6) ;
- repérer le point le plus chargé d'un arbre poussé, fléchi et tordu (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une contrainte dépend de la facette

Prenez le point A le plus sollicité de l'arbre du treuil. La flexion y tire la matière le long de l'axe ; la torsion la fait glisser autour de l'axe. Le [cours de flexion et torsion](flexion-torsion-arbres.md) a donné ces deux valeurs, $\sigma$ et $\tau$, sur la section droite.

Mais on peut couper la matière en A par n'importe quel plan. Chaque plan de coupe, ou **facette**, porte une contrainte différente : plus de traction sur l'une, plus de glissement sur une autre. L'**état de contrainte** en A est la donnée de toutes ces contraintes à la fois.

::: facile
On coupe la pièce en un point A.
On peut couper droit ou en biais.
Chaque coupe s'appelle une **facette**.
Chaque facette porte une contrainte différente.
L'ensemble s'appelle l'**état de contrainte**.
:::

## Un tableau de nombres suffit

On ne calcule pas les facettes une à une. Trois nombres suffisent en état plan : $\sigma_x$, $\sigma_y$ et $\tau_{xy}$, rangés dans un tableau carré, le **tenseur des contraintes**. Une multiplication par ce tableau donne la contrainte sur n'importe quelle facette.

Il existe toujours deux facettes perpendiculaires sans glissement : ce sont les **facettes principales**. Leurs contraintes normales, les **contraintes principales**, sont la plus grande et la plus petite traction en A.

```mermaid
flowchart TB
    A["Torseur de cohésion :<br/>N, Mt, Mf"] --> B["Contraintes sur la<br/>section : σx, τxy"]
    B --> C["Tenseur des contraintes<br/>(matrice symétrique)"]
    C --> D["Toute facette θ :<br/>σ(θ), τ(θ)"]
    D --> E["Cercle de Mohr"]
    E --> F["Contraintes principales<br/>σI, σII"]
    E --> G["Cisaillement<br/>maximal τ max"]
    F --> H["Critères de<br/>Tresca, von Mises"]
    G --> H
```

> **À retenir** : en un point, la contrainte **dépend de la facette**. Le **tenseur des contraintes** les donne toutes. Ses **valeurs propres** sont les contraintes principales, sur des facettes sans glissement.

::: facile
3 nombres décrivent l'état plan en A.
On les range dans un tableau 2 × 2.
Avec ce tableau, on trouve la contrainte sur toute facette.
Sur 2 facettes, le glissement est nul.
Elles portent la plus grande et la plus petite traction.
:::

## Un cercle pour tout voir

Quand la facette tourne d'un angle $\theta$, le couple $(\sigma\,;\,\tau)$ de sa contrainte décrit un cercle dans un plan gradué en $\sigma$ et en $\tau$. C'est le **cercle de Mohr**, du nom de l'ingénieur allemand Otto Mohr.

On y lit d'un coup d'œil les contraintes principales, aux deux bouts horizontaux, et le cisaillement maximal, égal au rayon. L'angle y est **doublé** : une facette qui tourne de 30° fait tourner son point de 60°. Avec la convention de ce cours, il tourne en sens inverse.

::: facile
La facette tourne.
Son point tourne sur un cercle.
Les 2 bouts du cercle sur l'axe : les contraintes principales.
Le rayon : le plus grand glissement.
Sur le cercle, les angles comptent double.
:::

# Les formules

## Le vecteur contrainte et le tenseur des contraintes

On coupe la pièce en M par une facette de **normale sortante** $\vec{n}$ (vecteur unitaire qui sort de la partie gardée). La partie enlevée exerce sur la facette une force par unité de surface : le **vecteur contrainte** $\vec{T}(M, \vec{n})$, en MPa. On le décompose sur $\vec{n}$ et sur $\vec{t}$, le vecteur $\vec{n}$ tourné de +90° :

$$\vec{T} = \sigma\,\vec{n} + \tau\,\vec{t}$$

![Vecteur contrainte sur une facette : on coupe la pièce par un plan passant par M ; sur la facette de normale sortante n, la partie enlevée exerce le vecteur contrainte T ; on le décompose en contrainte normale σ portée par n et contrainte tangentielle τ portée par t, n tourné de +90° ; flèches dans le sens positif](img/moh-facette.svg)

$\sigma > 0$ est une traction, $\sigma < 0$ une compression ; $\tau > 0$ agit dans le sens de $\vec{t}$. Le vecteur contrainte dépend linéairement de $\vec{n}$ : une matrice symétrique, le **tenseur des contraintes** $\overline{\overline{\sigma}}$, le donne par un produit (théorème de Cauchy) :

$$\vec{T}(M, \vec{n}) = \overline{\overline{\sigma}}(M)\,\vec{n} \qquad \overline{\overline{\sigma}} = \begin{pmatrix} \sigma_x & \tau_{xy} & \tau_{xz} \\ \tau_{xy} & \sigma_y & \tau_{yz} \\ \tau_{xz} & \tau_{yz} & \sigma_z \end{pmatrix}$$

**Ce que cela représente.**

- **Données.** Six nombres en M : trois contraintes normales sur la diagonale, trois tangentielles hors diagonale, en MPa.
- **Méthode.** Pour la facette $\vec{n} = \vec{x}$, le produit garde la 1re colonne : $\vec{T}(M, \vec{x}) = \sigma_x\,\vec{x} + \tau_{xy}\,\vec{y} + \tau_{xz}\,\vec{z}$.
- **Résultat.** Chaque colonne est le vecteur contrainte d'une facette du repère ; la symétrie $\tau_{yx} = \tau_{xy}$ vient de l'équilibre en moment d'un petit cube.
- **Interprétation.** Six nombres suffisent pour connaître la contrainte sur une infinité de facettes.

**État plan.** À la surface libre d'une pièce, la facette tangente à la surface ne porte rien : en prenant $\vec{z}$ normal à cette surface, $\sigma_z = \tau_{xz} = \tau_{yz} = 0$. Il reste le **tenseur plan** :

$$\overline{\overline{\sigma}} = \begin{pmatrix} \sigma_x & \tau_{xy} \\ \tau_{xy} & \sigma_y \end{pmatrix}$$

**Ce que cela représente.**

- **Données.** Trois nombres $\sigma_x$, $\sigma_y$, $\tau_{xy}$, dessinés sur un petit carré de côtés parallèles à $\vec{x}$ et $\vec{y}$.
- **Méthode.** Sur la face de normale $+\vec{x}$ : $\vec{T} = \sigma_x\,\vec{x} + \tau_{xy}\,\vec{y}$ ; sur la face $+\vec{y}$ : $\vec{T} = \tau_{xy}\,\vec{x} + \sigma_y\,\vec{y}$.
- **Résultat.** Sur la face $-\vec{x}$, $\vec{n}$ change de signe, donc $\vec{T} = -\sigma_x\,\vec{x} - \tau_{xy}\,\vec{y}$ : le carré est en équilibre.
- **Interprétation.** Le même $\tau_{xy}$ agit sur les faces $x$ et $y$ : les flèches de glissement « se suivent » deux par deux autour d'un coin.

![Élément plan en M : à gauche, le carré de côtés parallèles à x et y porte σx sur les faces x, σy sur les faces y et τxy sur les quatre faces, flèches dans le sens positif ; à droite, le coin coupé par la facette de normale n tournée de θ depuis x (sens trigonométrique), qui porte σ selon n et τ selon t](img/moh-element.svg)

::: demonstration Le vecteur contrainte sur une facette

**Données.** Un petit coin de matière en M, d'épaisseur $e$. Il a une face de normale $-\vec{x}$, une face de normale $-\vec{y}$ et la facette inclinée de longueur $ds$, de normale $\vec{n} = (\cos\theta\,;\,\sin\theta)$ ; état plan $\sigma_x$, $\sigma_y$, $\tau_{xy}$.

**On cherche.** Le vecteur contrainte $\vec{T}$ sur la facette inclinée.

**Raisonnement.** Démonstration directe : on écrit le principe fondamental de la statique (somme des forces nulle) pour le coin. Il est assez petit pour que les contraintes y soient constantes.

:::: calcul Vecteur contrainte sur la facette inclinée (théorème de Cauchy en plan)
- [3] Le coin est un triangle rectangle : sa face $x$ mesure $ds \cos\theta$ et sa face $y$ mesure $ds \sin\theta$, côtés de l'angle droit.
- [4] Sur la face de normale $-\vec{x}$, le vecteur contrainte est l'opposé de celui de la face $+\vec{x}$ : $-(\sigma_x\,;\,\tau_{xy})$.
- [4] Sur la face de normale $-\vec{y}$, de même : $-(\tau_{xy}\,;\,\sigma_y)$.
- [3] Somme des forces (contrainte fois aire, l'aire étant longueur fois $e$) en projection sur $\vec{x}$ :

  $$T_x\,ds\,e - \sigma_x\,ds \cos\theta\,e - \tau_{xy}\,ds \sin\theta\,e = 0$$

- [4] On divise par $ds\,e$, non nul, et on isole $T_x$.
- [2] Projection sur $\vec{x}$ :

  $$T_x = \sigma_x \cos\theta + \tau_{xy} \sin\theta$$

- [3] On fait de même en projection sur $\vec{y}$ :

  $$T_y\,ds\,e - \tau_{xy}\,ds \cos\theta\,e - \sigma_y\,ds \sin\theta\,e = 0$$

- [2] Projection sur $\vec{y}$, après division par $ds\,e$ :

  $$T_y = \tau_{xy} \cos\theta + \sigma_y \sin\theta$$

- [4] Ces deux lignes sont le produit de la matrice des trois contraintes par le vecteur colonne $(\cos\theta\,;\,\sin\theta)$.
- [1] Résultat :

  $$\begin{pmatrix} T_x \\ T_y \end{pmatrix} = \begin{pmatrix} \sigma_x & \tau_{xy} \\ \tau_{xy} & \sigma_y \end{pmatrix} \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix}$$

::::

**Conclusion.** Sur la facette de normale $\vec{n}$, $\vec{T} = \overline{\overline{\sigma}}\,\vec{n}$, en MPa.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Notion de vecteur-contrainte et tenseur des contraintes », p. 11-12](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour le résultat ; l'équilibre du coin est écrit pour ce cours.

:::

## La contrainte sur une facette tournée de θ

La facette de normale $\vec{n} = (\cos\theta\,;\,\sin\theta)$ fait l'angle $\theta$ avec $\vec{x}$, compté dans le sens trigonométrique ; $\vec{t} = (-\sin\theta\,;\,\cos\theta)$. Ses contraintes s'écrivent avec l'angle double $2\theta$ :

$$\sigma = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta$$

$$\tau = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta$$

**Ce que cela représente.**

- **Données.** $\sigma_x = 60$ MPa, $\sigma_y = -20$ MPa, $\tau_{xy} = 30$ MPa, facette $\theta = 30°$, donc $2\theta = 60°$.
- **Méthode.** On remplace dans les deux formules :

  $$\sigma = 20 + 40 \cos 60° + 30 \sin 60°$$

- **Résultat.** $\sigma = 20 + 20 + 25{,}98 \approx 66{,}0$ MPa et $\tau = -40 \sin 60° + 30 \cos 60° \approx -19{,}6$ MPa.
- **Interprétation.** Cette facette est plus tirée que la facette $x$ (66,0 MPa contre 60 MPa) et le glissement y est négatif : il agit dans le sens de $-\vec{t}$.

::: demonstration Les formules en angle double

**Données.** Tenseur plan $\overline{\overline{\sigma}}$ ; $\vec{n} = (\cos\theta\,;\,\sin\theta)$ ; $\vec{t} = (-\sin\theta\,;\,\cos\theta)$.

**On cherche.** $\sigma = \vec{n} \cdot \overline{\overline{\sigma}}\,\vec{n}$ et $\tau = \vec{t} \cdot \overline{\overline{\sigma}}\,\vec{n}$, en fonction de $2\theta$.

**Raisonnement.** Démonstration directe : on projette $\vec{T} = \overline{\overline{\sigma}}\,\vec{n}$ sur $\vec{n}$ et sur $\vec{t}$ par le produit scalaire, puis on passe à l'angle double par les formules de trigonométrie.

:::: calcul Contraintes sur la facette θ en fonction de 2θ
- [3] On note $c = \cos\theta$ et $s = \sin\theta$. Le produit matrice-vecteur donne :

  $$\vec{T} = \left(\sigma_x c + \tau_{xy} s\,;\,\tau_{xy} c + \sigma_y s\right)$$

- [3] La contrainte normale est le produit scalaire $\vec{T} \cdot \vec{n}$ :

  $$\sigma = \sigma_x c^2 + 2\tau_{xy} s c + \sigma_y s^2$$

- [4] Formules de l'angle double : $c^2 = \dfrac{1 + \cos 2\theta}{2}$, $s^2 = \dfrac{1 - \cos 2\theta}{2}$ et $2 s c = \sin 2\theta$.
- [4] On remplace, puis on regroupe les termes constants et les termes en $\cos 2\theta$ :

  $$\sigma = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta$$

- [3] La contrainte tangentielle est le produit scalaire $\vec{T} \cdot \vec{t}$ :

  $$\tau = -s\left(\sigma_x c + \tau_{xy} s\right) + c\left(\tau_{xy} c + \sigma_y s\right)$$

- [4] On développe : $\tau = -(\sigma_x - \sigma_y)\,s c + \tau_{xy}\left(c^2 - s^2\right)$.
- [4] Formules de l'angle double : $s c = \dfrac{\sin 2\theta}{2}$ et $c^2 - s^2 = \cos 2\theta$.
- [1] Résultat :

  $$\tau = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta$$

::::

**Conclusion.** Les fonctions $\sigma(\theta)$ et $\tau(\theta)$ ne dépendent que de $2\theta$ : leurs valeurs, en MPa, se répètent tous les 180°.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Contrainte normale et contrainte tangentielle », p. 18](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la projection ; le passage à l'angle double est détaillé pour ce cours.

:::

## Les contraintes principales : les valeurs propres du tenseur

Une **facette principale** ne porte aucun glissement : $\tau = 0$, et $\vec{T}$ est parallèle à $\vec{n}$. On cherche donc $\lambda$ et $\vec{n}$ avec $\overline{\overline{\sigma}}\,\vec{n} = \lambda\,\vec{n}$ : $\lambda$ est une **valeur propre** du tenseur et $\vec{n}$ un vecteur propre (voir [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md)). On note $\sigma_{\text{I}} \ge \sigma_{\text{II}}$ :

$$\sigma_{\text{I}} = \frac{\sigma_x + \sigma_y}{2} + R \qquad \sigma_{\text{II}} = \frac{\sigma_x + \sigma_y}{2} - R \qquad R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

La direction de $\sigma_{\text{I}}$ fait l'angle $\theta_p$ avec $\vec{x}$, celle de $\sigma_{\text{II}}$ est perpendiculaire :

$$\tan 2\theta_p = \frac{2\,\tau_{xy}}{\sigma_x - \sigma_y}$$

**Ce que cela représente.**

- **Données.** $\sigma_x = 60$ MPa, $\sigma_y = -20$ MPa, $\tau_{xy} = 30$ MPa.
- **Méthode.** Demi-somme et rayon :

  $$\frac{60 - 20}{2} = 20 \qquad R = \sqrt{40^2 + 30^2} = 50$$

- **Résultat.** $\sigma_{\text{I}} = 20 + 50 = 70$ MPa, $\sigma_{\text{II}} = 20 - 50 = -30$ MPa ; $\tan 2\theta_p = 60/80 = 0{,}75$, $2\theta_p \approx 36{,}9°$, $\theta_p \approx 18{,}4°$.
- **Interprétation.** La plus grande traction, 70 MPa, dépasse $\sigma_x = 60$ MPa : elle agit sur une facette tournée de 18,4°.

Deux angles ont cette tangente. On prend pour $2\theta_p$ celui qui a le signe de $\tau_{xy}$ et dont le cosinus a le signe de $\sigma_x - \sigma_y$ (fonction atan2 de l'ordinateur). Il donne la direction de $\sigma_{\text{I}}$, et non celle de $\sigma_{\text{II}}$.

::: demonstration Les contraintes principales

**Données.** Tenseur plan symétrique $\overline{\overline{\sigma}}$.

**On cherche.** Les valeurs de $\lambda$ pour lesquelles $\overline{\overline{\sigma}}\,\vec{n} = \lambda\,\vec{n}$ a une solution $\vec{n}$ non nulle, et l'angle de $\vec{n}$.

**Raisonnement.** Démonstration directe : le système $(\overline{\overline{\sigma}} - \lambda I)\,\vec{n} = \vec{0}$ a une solution non nulle si et seulement si son déterminant est nul ; c'est une équation du second degré en $\lambda$.

:::: calcul Valeurs propres d'une matrice 2 × 2 symétrique
- [3] On écrit que le déterminant de $\overline{\overline{\sigma}} - \lambda I$ est nul :

  $$\left(\sigma_x - \lambda\right)\left(\sigma_y - \lambda\right) - \tau_{xy}^2 = 0$$

- [4] On développe et on ordonne selon les puissances de $\lambda$ :

  $$\lambda^2 - \left(\sigma_x + \sigma_y\right)\lambda + \sigma_x \sigma_y - \tau_{xy}^2 = 0$$

- [3] Discriminant de ce trinôme :

  $$\Delta = \left(\sigma_x + \sigma_y\right)^2 - 4\left(\sigma_x \sigma_y - \tau_{xy}^2\right)$$

- [4] On développe le carré : $(\sigma_x + \sigma_y)^2 - 4\sigma_x\sigma_y = (\sigma_x - \sigma_y)^2$, donc $\Delta = (\sigma_x - \sigma_y)^2 + 4\tau_{xy}^2 \ge 0$ : une matrice symétrique a toujours des valeurs propres réelles.
- [4] On écrit $\sqrt{\Delta} = 2R$ avec $R = \sqrt{\left((\sigma_x - \sigma_y)/2\right)^2 + \tau_{xy}^2}$, en sortant le facteur 4 de la racine.
- [2] Les deux racines du trinôme sont $\lambda = \dfrac{(\sigma_x + \sigma_y) \pm 2R}{2}$.
- [3] Direction : la facette principale est celle où la fonction $\tau(\theta)$ s'annule, d'après la formule de $\tau$ :

  $$-\frac{\sigma_x - \sigma_y}{2}\sin 2\theta_p + \tau_{xy}\cos 2\theta_p = 0$$

- [4] Si $\sigma_x \ne \sigma_y$, alors $\cos 2\theta_p \ne 0$ : on divise par $\cos 2\theta_p$, puis on isole la tangente. Si $\sigma_x = \sigma_y$ et $\tau_{xy} \ne 0$, il reste $\cos 2\theta_p = 0$, soit $\theta_p = \pm 45°$.
- [4] Deux angles conviennent, à 180° l'un de l'autre pour $2\theta_p$. On garde celui où $\cos 2\theta_p = (\sigma_x - \sigma_y)/(2R)$ et $\sin 2\theta_p = \tau_{xy}/R$. La formule de $\sigma(\theta)$ y donne :

  $$\sigma = \frac{\sigma_x + \sigma_y}{2} + \frac{1}{R}\left[\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2\right] = \frac{\sigma_x + \sigma_y}{2} + R$$

- [4] C'est bien la direction de $\sigma_{\text{I}}$ ; l'autre angle donne $\sigma_{\text{II}}$.
- [1] Résultat :

  $$\sigma_{\text{I, II}} = \frac{\sigma_x + \sigma_y}{2} \pm R \qquad \tan 2\theta_p = \frac{2\,\tau_{xy}}{\sigma_x - \sigma_y}$$

::::

**Conclusion.** Les contraintes principales sont $\sigma_{\text{I, II}} = (\sigma_x + \sigma_y)/2 \pm R$, en MPa, sur deux facettes perpendiculaires repérées par $\tan 2\theta_p = 2\tau_{xy}/(\sigma_x - \sigma_y)$.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Directions principales, contraintes principales », p. 18](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour les valeurs propres ; le cas plan est calculé pour ce cours.

:::

**Deux contrôles rapides.** La somme des valeurs propres vaut la trace, $\sigma_{\text{I}} + \sigma_{\text{II}} = \sigma_x + \sigma_y$ ; leur produit vaut le déterminant, $\sigma_{\text{I}}\,\sigma_{\text{II}} = \sigma_x\sigma_y - \tau_{xy}^2$. Sur l'exemple : $70 - 30 = 60 - 20$ et $70 \times (-30) = -1\,200 - 900$.

## Le cercle de Mohr

On pose $C = (\sigma_x + \sigma_y)/2$, l'abscisse du **centre**. Pour toutes les facettes, le point $(\sigma\,;\,\tau)$ est sur le cercle de centre $(C\,;\,0)$ et de rayon $R$ :

$$\left(\sigma - C\right)^2 + \tau^2 = R^2$$

**Convention de ce cours**, suivie par tous les dessins :

- **Axes.** $\sigma$ vers la droite, $\tau$ vers le haut, même échelle sur les deux.
- **Signe de τ.** $\tau$ est compté sur $\vec{t}$, le vecteur $\vec{n}$ tourné de +90°.
- **Sens de rotation.** Quand la facette tourne de $+\theta$ (sens trigonométrique), son point tourne de $2\theta$ dans le **sens horaire** autour du centre.

D'autres manuels portent $\tau$ vers le bas, ou le comptent sur $-\vec{t}$ : le point tourne alors dans le même sens que la facette. Lisez toujours la convention d'un ouvrage avant d'utiliser son cercle.

**Ce que cela représente.**

- **Données.** $\sigma_x = 60$ MPa, $\sigma_y = -20$ MPa, $\tau_{xy} = 30$ MPa ; facette $x$ ($\theta = 0$) et facette $y$ ($\theta = 90°$).
- **Méthode.** Le point de la facette $x$ est $X(\sigma_x\,;\,\tau_{xy})$ ; celui de la facette $y$ est $Y(\sigma_y\,;\,-\tau_{xy})$, car sur cette facette $\vec{t} = -\vec{x}$ :

  $$C = \frac{60 + (-20)}{2} = 20 \text{ MPa}$$

- **Résultat.** $X(60\,;\,30)$ et $Y(-20\,;\,-30)$ sont diamétralement opposés ; le cercle a pour centre $(20\,;\,0)$ et pour rayon $R = 50$ MPa.
- **Interprétation.** Deux facettes perpendiculaires (90°) donnent deux points opposés (180°) : c'est l'angle doublé.

![Cercle de Mohr exact de l'état σx = 60 MPa, σy = −20 MPa, τxy = 30 MPa (même échelle sur σ et τ, τ vers le haut) : centre C (20 ; 0), rayon 50 MPa, point X (60 ; 30) de la facette x, point Y (−20 ; −30) de la facette y ; contraintes principales σI = 70 MPa et σII = −30 MPa ; angle 2θp = 36,9° du point X au point P1, sens horaire ; facette θ = 30° : point M (66 ; −19,6) à 60° de X, sens horaire](img/moh-cercle.svg)

::: demonstration Le cercle et son sens de parcours

**Données.** Les fonctions $\sigma(\theta)$ et $\tau(\theta)$ du paragraphe précédent ; $a = (\sigma_x - \sigma_y)/2$, $b = \tau_{xy}$, donc $R^2 = a^2 + b^2$.

**On cherche.** La courbe décrite par le point $(\sigma\,;\,\tau)$ quand $\theta$ varie, et son sens de parcours.

**Raisonnement.** Démonstration directe : on élimine $\theta$ grâce à la relation $\cos^2 + \sin^2 = 1$, puis on reconnaît une rotation.

:::: calcul Équation et sens de parcours du cercle de Mohr
- [3] Avec $a$ et $b$, les deux formules s'écrivent :

  $$\sigma - C = a \cos 2\theta + b \sin 2\theta \qquad \tau = -a \sin 2\theta + b \cos 2\theta$$

- [4] On élève au carré : $(\sigma - C)^2 = a^2\cos^2 2\theta + 2ab\cos 2\theta\sin 2\theta + b^2\sin^2 2\theta$.
- [4] De même : $\tau^2 = a^2\sin^2 2\theta - 2ab\cos 2\theta\sin 2\theta + b^2\cos^2 2\theta$.
- [3] On ajoute : les doubles produits s'annulent, et $\cos^2 2\theta + \sin^2 2\theta = 1$ :

  $$\left(\sigma - C\right)^2 + \tau^2 = a^2 + b^2 = R^2$$

- [3] Sens : la fonction $\theta \mapsto (\sigma - C\,;\,\tau)$ est le vecteur $(a\,;\,b)$ multiplié par la matrice de rotation d'angle $-2\theta$ :

  $$\begin{pmatrix} \sigma - C \\ \tau \end{pmatrix} = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ -\sin 2\theta & \cos 2\theta \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix}$$

- [4] Une rotation d'angle $-2\theta$, avec $\theta > 0$, tourne dans le sens horaire quand l'axe $\tau$ est vers le haut.
- [1] Résultat : le point est sur le cercle de centre $(C\,;\,0)$ et de rayon $R$. Il part de $X(\sigma_x\,;\,\tau_{xy})$ en tournant de $2\theta$ dans le sens horaire.

::::

**Conclusion.** Le lieu des points $(\sigma\,;\,\tau)$ est le cercle de centre $(C\,;\,0)$ et de rayon $R$, en MPa. La facette $\theta$ est à l'angle $2\theta$ de $X$, dans le sens horaire.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Cercles de Mohr », p. 19-20](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : même convention, le point tourne d'un angle double dans le sens opposé.

:::

## Le cisaillement maximal

Sur le cercle, $|\tau|$ est le plus grand en haut et en bas : $|\tau| = R$. Ces points sont à 90° des points principaux sur le cercle, donc sur les facettes à 45° des directions principales. Ces facettes portent aussi la contrainte normale $C$.

$$\tau_{\max,\,\text{plan}} = R = \frac{\sigma_{\text{I}} - \sigma_{\text{II}}}{2}$$

En un point de la surface, la 3e contrainte principale est nulle. On range les trois valeurs $\sigma_{\text{I}}$, $\sigma_{\text{II}}$ et 0 dans l'ordre $\sigma_1 \ge \sigma_2 \ge \sigma_3$ ; on trace un cercle sur chaque paire. Le plus grand cercle donne le **cisaillement maximal** en tout point :

$$\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}$$

::: demonstration Le plus grand des trois cercles

**Données.** Les trois contraintes principales $\sigma_1 \ge \sigma_2 \ge \sigma_3$, en MPa. Dans le repère principal, une facette quelconque a pour normale $\vec{n} = (n_1\,;\,n_2\,;\,n_3)$, avec $n_1^2 + n_2^2 + n_3^2 = 1$.

**On cherche.** La plus grande valeur de $|\tau|$ sur toutes les facettes.

**Raisonnement.** Démonstration directe : on montre que tous les points $(\sigma\,;\,\tau)$ sont dans le cercle construit sur $\sigma_1$ et $\sigma_3$, puis qu'une facette atteint son sommet.

:::: calcul Tous les points sont dans le grand cercle
- [3] Le tenseur est diagonal : $\vec{T} = (\sigma_1 n_1\,;\,\sigma_2 n_2\,;\,\sigma_3 n_3)$. On en tire la contrainte normale et la norme de $\vec{T}$ :

  $$\sigma = \sigma_1 n_1^2 + \sigma_2 n_2^2 + \sigma_3 n_3^2 \qquad \sigma^2 + \tau^2 = \sigma_1^2 n_1^2 + \sigma_2^2 n_2^2 + \sigma_3^2 n_3^2$$

- [4] On forme $\sigma^2 + \tau^2 - (\sigma_1 + \sigma_3)\,\sigma + \sigma_1\sigma_3$, en écrivant $\sigma_1\sigma_3 = \sigma_1\sigma_3\,(n_1^2 + n_2^2 + n_3^2)$. Chaque $n_i^2$ est multiplié par $(\sigma_i - \sigma_1)(\sigma_i - \sigma_3)$, nul pour $i = 1$ et $i = 3$ :

  $$\sigma^2 + \tau^2 - (\sigma_1 + \sigma_3)\,\sigma + \sigma_1\sigma_3 = (\sigma_2 - \sigma_1)(\sigma_2 - \sigma_3)\,n_2^2$$

- [4] Le membre de droite est négatif ou nul, car $\sigma_3 \le \sigma_2 \le \sigma_1$. On complète le carré à gauche :

  $$\left(\sigma - \frac{\sigma_1 + \sigma_3}{2}\right)^2 + \tau^2 \le \left(\frac{\sigma_1 - \sigma_3}{2}\right)^2$$

- [4] Donc $|\tau| \le (\sigma_1 - \sigma_3)/2$ sur toute facette. L'égalité est atteinte pour $n_2 = 0$ et $n_1^2 = n_3^2 = 1/2$ : la facette à 45° entre les directions 1 et 3.
- [1] Résultat :

  $$\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}$$

::::

**Conclusion.** Le cisaillement maximal, en MPa, est le rayon du plus grand des trois cercles.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Cercles de Mohr », p. 19-20](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** $\sigma_{\text{I}} = 70$ MPa, $\sigma_{\text{II}} = -30$ MPa, et 0 sur la facette de la surface.
- **Méthode.** On range : $\sigma_1 = 70$, $\sigma_2 = 0$, $\sigma_3 = -30$, puis $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = (70 + 30)/2$.
- **Résultat.** $\tau_{\max} = 50$ MPa $= R$ : quand $\sigma_{\text{I}}$ et $\sigma_{\text{II}}$ sont de signes contraires, le cercle du plan est le plus grand.
- **Interprétation.** Si $\sigma_{\text{I}} = 100$ et $\sigma_{\text{II}} = 40$ MPa, $R = 30$ MPa mais $\tau_{\max} = (100 - 0)/2 = 50$ MPa : le plus grand glissement sort du plan.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\vec{n}$, $\vec{t}$ | normale sortante de la facette, et $\vec{n}$ tourné de +90° | facette à 60° de l'axe de l'arbre |
| $\vec{T}$ | vecteur contrainte sur la facette (MPa) | $\vec{T} = \overline{\overline{\sigma}}\,\vec{n}$ |
| $\overline{\overline{\sigma}}$ | tenseur des contraintes, matrice symétrique (MPa) | $\sigma_x = 41{,}1$, $\tau_{xy} = 27{,}4$ au point A de l'arbre |
| $\sigma$, $\tau$ | contraintes normale et tangentielle sur une facette (MPa) | 34,0 et −31,5 MPa sur le défaut de l'exercice 6 |
| $\theta$ | angle de $\vec{x}$ à $\vec{n}$, sens trigonométrique (°) | 60° pour le défaut de l'exercice 6 |
| $C$, $R$ | centre et rayon du cercle de Mohr (MPa) | 20,6 et 34,3 MPa pour l'arbre |
| $\sigma_{\text{I}}$, $\sigma_{\text{II}}$ | contraintes principales du plan (MPa) | 54,8 et −13,7 MPa pour l'arbre |
| $\theta_p$ | angle de $\vec{x}$ à la direction de $\sigma_{\text{I}}$ (°) | 26,6° pour l'arbre |
| $\sigma_1 \ge \sigma_2 \ge \sigma_3$ | les trois contraintes principales rangées (MPa) | 54,8 ; 0 ; −13,7 MPa |
| $\tau_{\max}$ | cisaillement maximal, $(\sigma_1 - \sigma_3)/2$ (MPa) | 34,3 MPa pour l'arbre |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torsion :<br/>τ = 16 Mt/(π d³)"] --> M["État de contrainte<br/>et cercle de Mohr"]
    B["Flexion et torsion<br/>des arbres : σ et τ en A"] --> M
    C["Cisaillement :<br/>τ, Reg"] --> M
    D["Algèbre linéaire :<br/>valeurs propres"] --> M
    M --> E["Critères de Tresca<br/>et de von Mises"]
    M --> F["Élasticité 3D<br/>(fil 6)"]
```

Ce cours relie ce que vous savez déjà :

- la [torsion](../fil-1-bases/torsion.md) et les [contraintes de flexion](../fil-2-flexion/contraintes-flexion.md) donnent $\tau$ et $\sigma$ sur la section droite ;
- le cours de [flexion et torsion des arbres](flexion-torsion-arbres.md) les réunit au point le plus sollicité de l'arbre du treuil et retient $d = 45$ mm ;
- le [cisaillement](../fil-1-bases/cisaillement.md) a introduit $\tau$ et la résistance au glissement $R_{eg}$ ;
- l'[algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) donne les valeurs propres d'une matrice symétrique.

Les [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) partent des contraintes principales $\sigma_1$, $\sigma_2$, $\sigma_3$ trouvées ici. L'élasticité en trois dimensions (fil 6) reprend le tenseur $3 \times 3$ complet et le relie au tenseur des déformations.

# Exemple travaillé

**Au point A le plus sollicité de l'arbre du tambour du treuil ($d = 45$ mm), écrire le tenseur des contraintes et tracer le cercle de Mohr. Trouver ensuite les contraintes principales, leurs directions et le cisaillement maximal.**

Le diamètre de 45 mm est celui retenu dans le cours de [flexion et torsion des arbres](flexion-torsion-arbres.md).

![Arbre du tambour du treuil, d = 45 mm, sur deux paliers distants de 300 mm, tambour au milieu : le câble tire F = 4 905 N vers le bas, le réducteur, à gauche, donne M_t = 490,5 N·m ; au point A, en bas de la section juste à gauche du milieu, côté réducteur (fibre tendue), l'élément de surface porte σx = 41,1 MPa et τxy = 27,4 MPa, flèches dans le sens réel](img/moh-treuil.svg)

**Étape 1, les efforts dans la section.** Le câble agit au milieu de l'arbre. Juste à gauche du milieu, côté réducteur, le moment fléchissant est maximal (poutre sur deux appuis chargée en son milieu) et le couple du réducteur est entier :

$$M_f = \frac{F\,\ell}{4} = \frac{4\,905 \times 300}{4} = 367\,875 \text{ N·mm}$$

$$M_t = F\,r = 4\,905 \times 100 = 490\,500 \text{ N·mm}$$

**Étape 2, les contraintes en A.** Le câble tire vers le bas : l'arbre fléchit vers le bas et sa fibre inférieure, où est A, est tendue. À la surface :

$$\sigma_x = \frac{32\,M_f}{\pi d^3} = \frac{32 \times 367\,875}{\pi \times 45^3} \approx 41{,}1 \text{ MPa}$$

$$\tau_{xy} = \frac{16\,M_t}{\pi d^3} = \frac{16 \times 490\,500}{\pi \times 45^3} \approx 27{,}4 \text{ MPa}$$

L'effort tranchant de flexion n'ajoute rien ici : sa contrainte est nulle en haut et en bas de la section.

**Étape 3, le tenseur.** On travaille dans le **repère local** de A. $\vec{x}$ est le long de l'axe et $\vec{z}$ est normal à la surface libre. $\vec{y}$ est tangent au cercle de la section, dans le sens qui donne $\tau_{xy} > 0$. Rien ne tire selon $\vec{y}$ ni selon $\vec{z}$ :

$$\overline{\overline{\sigma}}_A = \begin{pmatrix} 41{,}1 & 27{,}4 \\ 27{,}4 & 0 \end{pmatrix} \text{ MPa}$$

**Étape 4, le cercle de Mohr.** $X(41{,}1\,;\,27{,}4)$ et $Y(0\,;\,-27{,}4)$ ; le centre et le rayon valent :

$$C = \frac{\sigma_x + \sigma_y}{2} = \frac{41{,}1 + 0}{2} \approx 20{,}6 \text{ MPa}$$

$$R = \sqrt{20{,}56^2 + 27{,}41^2} \approx 34{,}3 \text{ MPa}$$

**Étape 5, les contraintes principales.** On ajoute et on retranche le rayon au centre :

$$\sigma_{\text{I}} = C + R \approx 54{,}8 \text{ MPa} \qquad \sigma_{\text{II}} = C - R \approx -13{,}7 \text{ MPa}$$

**Étape 6, les directions principales.** Le rapport ne dépend pas du diamètre : $2\tau_{xy}/\sigma_x = M_t/M_f = 490\,500/367\,875$.

$$\tan 2\theta_p = \frac{2 \times 27{,}41}{41{,}12} = \frac{4}{3}$$

D'où $2\theta_p \approx 53{,}1°$ et $\theta_p \approx 26{,}6°$ : $\sigma_{\text{I}}$ agit à 26,6° de l'axe, $\sigma_{\text{II}}$ à $26{,}6° + 90° = 116{,}6°$.

**Étape 7, le cisaillement maximal.** $\sigma_{\text{I}} > 0 > \sigma_{\text{II}}$ : on range $\sigma_1 = 54{,}8$, $\sigma_2 = 0$, $\sigma_3 = -13{,}7$ MPa, et le cercle du plan est le plus grand :

$$\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2} = \frac{54{,}8 + 13{,}7}{2} \approx 34{,}3 \text{ MPa}$$

![Cercle de Mohr exact du point A de l'arbre du treuil (d = 45 mm) : X (41,1 ; 27,4), Y (0 ; −27,4), centre C (20,6 ; 0), rayon R = 34,3 MPa ; σI = 54,8 MPa, σII = −13,7 MPa ; 2θp = 53,1° du point X au point P1, sens horaire ; τ max = 34,3 MPa en haut et en bas du cercle ; à droite, l'élément tourné de θp = 26,6° ne porte que σI (traction) et |σII| = 13,7 MPa (compression), flèches dans le sens réel](img/moh-cercle-ex.svg)

**Sur le graphe.**

- **Cercle bleu.** Il passe par X et Y, de centre 20,6 MPa et de rayon 34,3 MPa, tracé à la même échelle sur $\sigma$ et $\tau$.
- **Points violets.** Les bouts sur l'axe : $\sigma_{\text{I}} = 54{,}8$ MPa et $\sigma_{\text{II}} = -13{,}7$ MPa.
- **Arc violet.** De X à $\sigma_{\text{I}}$, 53,1° dans le sens horaire : la facette principale est tournée de 26,6° dans le sens trigonométrique.
- **Élément de droite.** Tourné de 26,6°, il ne glisse plus : traction de 54,8 MPa, compression de 13,7 MPa.
- **Interprétation.** La plus grande traction, 54,8 MPa, dépasse de 33 % la flexion seule (41,1 MPa) : la torsion ne s'ajoute pas « à part ».

**Limite de ce calcul.** L'arbre tourne : un point de sa surface passe en bas, puis en haut. Sa contrainte de flexion change de signe à chaque tour. Le calcul fait ici est statique. La tenue aux cycles se vérifie dans le cours sur la [fatigue](../fil-5-fatigue/fatigue-wohler.md).

# Pièges classiques

> **Piège classique** : oublier de doubler l'angle. **Copie fautive :** « exercice 6 : la facette est à 60°, je tourne de 60° sur le cercle ». **Diagnostic :** les formules contiennent $2\theta$, pas $\theta$. **Correction :** le point tourne de 120°, dans le sens horaire avec la convention de ce cours.

> **Piège n°2** : placer le point de la facette $y$ du mauvais côté. **Copie fautive :** « exercice 1 : $X(80\,;\,40)$ et $Y(20\,;\,40)$ ». **Diagnostic :** sur la facette $y$, $\vec{t} = -\vec{x}$, donc le signe change. **Correction :** $Y(20\,;\,-40)$, à l'opposé de $X$.

> **Piège n°3** : oublier la troisième contrainte principale. **Copie fautive :** « exercice 4 : $\tau_{\max} = R = 25$ MPa ». **Diagnostic :** 100 et 50 MPa ont le même signe, et la troisième vaut 0. **Correction :** $\tau_{\max} = (100 - 0)/2 = 50$ MPa, le double.

> **Piège n°4** : confondre les deux directions principales. **Copie fautive :** « exercice 5 : $\arctan(-60/100) \approx -31°$, donc $\sigma_{\text{I}}$ est à $-31°$ ». **Diagnostic :** cet angle est $2\theta_p$. **Correction :** $\theta_p \approx -15{,}5°$ ; on contrôle en calculant $\sigma(\theta_p)$, qui doit donner 48,3 MPa.

> **Piège n°5** : ajouter $\sigma$ et $\tau$. **Copie fautive :** « arbre du treuil : $41{,}1 + 27{,}4 = 68{,}5$ MPa de traction ». **Diagnostic :** ces deux contraintes n'ont pas la même direction. **Correction :** on passe par le cercle : $20{,}6 + 34{,}3 \approx 54{,}8$ MPa.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le cercle d'un état plan donné

**Difficulté : 1/5**

**Énoncé.** En un point d'une plaque, on connaît l'état plan de contrainte : $\sigma_x = 80$ MPa, $\sigma_y = 20$ MPa et $\tau_{xy} = 40$ MPa.

1. Calculer le centre $C$ et le rayon $R$ du cercle de Mohr.
2. En déduire les contraintes principales $\sigma_{\text{I}}$ et $\sigma_{\text{II}}$ et l'angle $\theta_p$ de la direction de $\sigma_{\text{I}}$.
3. Que vaut le cisaillement maximal dans le plan ?

**Solution**

1. **Cercle.** $C = (80 + 20)/2 = 50$ MPa et $R = \sqrt{30^2 + 40^2} = 50$ MPa.
2. **Contraintes principales.** $\sigma_{\text{I}} = 100$ MPa et $\sigma_{\text{II}} = 0$ ; $\tan 2\theta_p = 80/60$, d'où $2\theta_p \approx 53{,}1°$ et $\theta_p \approx 26{,}6°$.
3. **Cisaillement.** $\tau_{\max,\,\text{plan}} = R = 50$ MPa, sur les facettes à 45° des directions principales.

::: demonstration

**Données.** $\sigma_x = 80$ MPa ; $\sigma_y = 20$ MPa ; $\tau_{xy} = 40$ MPa.

**On cherche.** $C$, $R$, $\sigma_{\text{I}}$, $\sigma_{\text{II}}$, $\theta_p$ et $\tau_{\max,\,\text{plan}}$.

**Raisonnement.** Démonstration directe : on applique les formules du centre, du rayon et de l'angle principal.

:::: calcul Cercle de Mohr d'un état plan
- [3] Centre et rayon :

  $$C = \frac{\sigma_x + \sigma_y}{2} \qquad R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

- [2] Application numérique :

  $$C = \frac{80 + 20}{2} = 50 \text{ MPa} \qquad R = \sqrt{30^2 + 40^2} = 50 \text{ MPa}$$

- [4] Contraintes principales : $\sigma_{\text{I}} = C + R = 100$ MPa et $\sigma_{\text{II}} = C - R = 0$ MPa.
- [2] Angle, avec $\tan 2\theta_p = 2\tau_{xy}/(\sigma_x - \sigma_y)$ : $\tan 2\theta_p = 80/60 \approx 1{,}333$ ; $\tau_{xy} > 0$ et $\sigma_x - \sigma_y > 0$, donc $2\theta_p \approx 53{,}1°$ et $\theta_p \approx 26{,}6°$.
- [4] Contrôle par la trace : $100 + 0 = 80 + 20$.
- [1] Résultat :

  $$\sigma_{\text{I}} = 100 \text{ MPa} \qquad \sigma_{\text{II}} = 0 \qquad \theta_p \approx 26{,}6° \qquad \tau_{\max,\,\text{plan}} = 50 \text{ MPa}$$

::::

**Conclusion.** Le cercle a pour centre 50 MPa et pour rayon 50 MPa. $\sigma_{\text{I}} = 100$ MPa sur la facette tournée de 26,6°, et $\sigma_{\text{II}} = 0$ : vu dans ses directions principales, ce point est en traction simple. Le cisaillement maximal dans le plan vaut 50 MPa.

:::

```python run
import math

SIGMA_X = 80.0   # MPa
SIGMA_Y = 20.0   # MPa
TAU_XY = 40.0    # MPa


def fr(value, digits=0):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


centre = (SIGMA_X + SIGMA_Y) / 2
radius = math.hypot((SIGMA_X - SIGMA_Y) / 2, TAU_XY)
angle = math.degrees(math.atan2(2 * TAU_XY, SIGMA_X - SIGMA_Y)) / 2
print(f"C = {fr(centre)} MPa, R = {fr(radius)} MPa")
print(f"σI = {fr(centre + radius)} MPa, σII = {fr(centre - radius)} MPa")
print(f"2θp = {fr(2 * angle, 1)}°, θp = {fr(angle, 1)}°")
print(f"τ max dans le plan = {fr(radius)} MPa")
```

![Exercice 1 : cercle de Mohr exact de l'état σx = 80 MPa, σy = 20 MPa, τxy = 40 MPa (même échelle sur σ et τ, τ vers le haut) : centre C (50 ; 0), rayon 50 MPa ; X (80 ; 40), Y (20 ; −40) ; σI = 100 MPa et σII = 0 ; 2θp = 53,1° de CX à P1, sens horaire ; τ = 50 MPa en haut du cercle](img/moh-plaque.svg)

**Sur le graphe.**

- **Points X et Y.** Les facettes $x$ et $y$ sont aux deux bouts d'un diamètre.
- **Points P1 et P2.** Les contraintes principales, 100 MPa et 0 : le cercle passe par l'origine.
- **Arc violet.** De $X$ à $P_1$, 53,1° sur le cercle, soit 26,6° pour la facette.
- **Interprétation.** Un état qui paraît mêler traction et cisaillement n'est, dans les bonnes directions, qu'une traction simple de 100 MPa.

## Exercice 2 — Traction simple et facettes inclinées

**Difficulté : 2/5**

Une éprouvette d'acier S235 est tirée jusqu'à sa limite élastique : $\sigma_x = \sigma = R_e = 235$ MPa, $\sigma_y = \tau_{xy} = 0$.

1. Calculer $\sigma$ et $\tau$ sur les facettes $\theta = 30°$ et $\theta = 45°$.
2. Sur quelle facette le glissement est-il le plus grand ? Que vaut-il ?
3. Tracer le cercle de Mohr et relier le résultat aux bandes de glissement à 45° observées sur l'éprouvette.

**Solution**

1. **Facettes.** $\sigma = \sigma_x\cos^2\theta$ et $\tau = -(\sigma_x/2)\sin 2\theta$ : à 30°, 176,3 MPa et −101,8 MPa ; à 45°, 117,5 MPa et −117,5 MPa.
2. **Maximum.** $|\tau|$ est maximal pour $\sin 2\theta = \pm 1$, soit $\theta = 45°$ ou 135° : $|\tau|_{\max} = \sigma_x/2 = 117{,}5$ MPa.
3. **Cercle.** Il va de 0 à 235 MPa : centre 117,5 MPa, rayon 117,5 MPa. Les bandes de glissement suivent les facettes à 45°, où le glissement est maximal.

::: demonstration

**Données.** $\sigma_x = 235$ MPa ; $\sigma_y = 0$ ; $\tau_{xy} = 0$.

**On cherche.** Les fonctions $\sigma(\theta)$ et $\tau(\theta)$, leurs valeurs à 30° et 45°, et le maximum de $|\tau|$.

**Raisonnement.** Démonstration directe : on remplace dans les formules en $2\theta$, puis on étudie la fonction $\tau(\theta)$.

:::: calcul Traction simple sur une facette θ
- [3] Avec $\sigma_y = \tau_{xy} = 0$, les formules en $2\theta$ deviennent :

  $$\sigma(\theta) = \frac{\sigma_x}{2}\left(1 + \cos 2\theta\right) \qquad \tau(\theta) = -\frac{\sigma_x}{2}\sin 2\theta$$

- [4] Formule de l'angle double, $1 + \cos 2\theta = 2\cos^2\theta$ : donc $\sigma(\theta) = \sigma_x\cos^2\theta$.
- [3] On dérive la fonction $\tau(\theta)$ ; la dérivée de $\sin 2\theta$ est $2\cos 2\theta$ :

  $$\tau'(\theta) = -\sigma_x \cos 2\theta$$

- [4] $\tau'(\theta) = 0$ pour $\cos 2\theta = 0$, soit $2\theta = 90°$ ou $270°$ ; alors $\sin 2\theta = \pm 1$, les valeurs extrêmes du sinus : $|\tau|_{\max} = \sigma_x/2$.
- [2] À 30° : $\cos^2 30° = 0{,}75$ et $\sin 60° \approx 0{,}866$ :

  $$\sigma = 235 \times 0{,}75 \approx 176{,}3 \text{ MPa} \qquad \tau = -117{,}5 \times 0{,}866 \approx -101{,}8 \text{ MPa}$$

- [2] À 45° : $\cos^2 45° = 0{,}5$ et $\sin 90° = 1$, d'où $\sigma = 117{,}5$ MPa et $\tau = -117{,}5$ MPa.
- [1] Résultat :

  $$|\tau|_{\max} = 117{,}5 \text{ MPa} \quad \text{pour} \quad \theta = 45° \text{ ou } 135°$$

::::

**Conclusion.** À 30°, $\sigma \approx 176{,}3$ MPa et $\tau \approx -101{,}8$ MPa ; le plus grand glissement, 117,5 MPa, agit sur les facettes à 45° de l'axe de traction.

:::

```python run
import math

SIGMA_X = 235.0          # MPa, Re of S235
FACET_ANGLES = (30, 45)  # degrees
MAX_SLIP_ANGLE = 45      # degrees, where sin 2θ = 1


def fr(value, digits=1):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


def stresses_on_facet(theta_deg):
    """Normal and shear stress on the facet θ, in simple tension."""
    two_theta = math.radians(2 * theta_deg)
    sigma = SIGMA_X / 2 * (1 + math.cos(two_theta))
    tau = -SIGMA_X / 2 * math.sin(two_theta)
    return sigma, tau


for angle in FACET_ANGLES:
    sigma, tau = stresses_on_facet(angle)
    print(f"θ = {angle}° : σ = {fr(sigma, 2)} MPa, τ = {fr(tau)} MPa")
tau_max = SIGMA_X / 2
print(f"glissement maximal = {fr(tau_max)} MPa à {MAX_SLIP_ANGLE}°")
```

![Traction simple σ = 235 MPa, graphes exacts en fonction de l'angle θ de la facette, de 0 à 180° : σn = σ cos²θ (violet) et τ = −(σ/2) sin 2θ (rouge) ; en θ = 30°, σn = 176,3 MPa et τ = −101,8 MPa ; en θ = 45°, σn = 117,5 MPa et τ = −117,5 MPa, le plus grand glissement](img/moh-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe violette.** $\sigma_n = \sigma\cos^2\theta$ part de 235 MPa, s'annule à 90° (facette parallèle à l'effort) et revient à 235 MPa à 180°.
- **Courbe rouge.** $\tau$ atteint −117,5 MPa à 45° et +117,5 MPa à 135°.
- **Points orange.** À 30° : 176,3 et −101,8 MPa ; à 45° : 117,5 et −117,5 MPa.
- **Interprétation.** En traction simple, le glissement maximal vaut la moitié de la traction : c'est l'origine de $R_{eg} \approx 0{,}5\,R_e$, justifiée par le critère de Tresca.

## Exercice 3 — Cisaillement pur dans l'arbre moteur

**Difficulté : 3/5**

L'arbre moteur du palan, de 12 mm, transmet 9,88 N·m (cours de [torsion](../fil-1-bases/torsion.md), exercice 1). À sa surface, $\sigma_x = \sigma_y = 0$ et $\tau_{xy} = 16\,M_t/(\pi d^3)$.

1. Calculer $\tau_{xy}$ et écrire le tenseur.
2. Trouver les contraintes principales et leurs directions.
3. Expliquer pourquoi une craie, ou un arbre en fonte, tordu jusqu'à la rupture casse selon une hélice à 45°.

**Solution**

1. **Tenseur.** $\tau_{xy} = 16 \times 9\,879/(\pi \times 12^3) \approx 29{,}1$ MPa ; la diagonale est nulle.
2. **Principales.** $\sigma_{\text{I}} = 29{,}1$ MPa et $\sigma_{\text{II}} = -29{,}1$ MPa, à $\theta_p = 45°$ et 135° de l'axe.
3. **Rupture.** Un matériau fragile casse quand la traction est trop forte : la fissure est perpendiculaire à $\sigma_{\text{I}}$, donc à 45° de l'axe, et suit une hélice. Un acier ductile, lui, cède par glissement, sur la section droite.

::: demonstration

**Données.** $M_t = 9\,879$ N·mm ; $d = 12$ mm ; $\sigma_x = \sigma_y = 0$.

**On cherche.** $\tau_{xy}$, les valeurs propres du tenseur et l'angle $\theta_p$.

**Raisonnement.** Démonstration directe : la formule de torsion donne $\tau_{xy}$, l'équation des valeurs propres donne les contraintes principales.

:::: calcul Valeurs propres du cisaillement pur
- [3] Contrainte de torsion à la surface :

  $$\tau_{xy} = \frac{16\,M_t}{\pi d^3}$$

- [2] Application numérique :

  $$\tau_{xy} = \frac{16 \times 9\,879}{\pi \times 12^3} \approx 29{,}1 \text{ MPa}$$

- [3] Le déterminant de $\overline{\overline{\sigma}} - \lambda I$ est nul :

  $$\left(0 - \lambda\right)\left(0 - \lambda\right) - \tau_{xy}^2 = 0$$

- [4] On développe : $\lambda^2 = \tau_{xy}^2$, et $\tau_{xy} > 0$ : les racines sont $\lambda = \pm\tau_{xy}$.
- [3] Direction : $\sigma_x - \sigma_y = 0$, la tangente n'existe pas ; on revient à la fonction $\tau(\theta) = \tau_{xy}\cos 2\theta$, qui s'annule pour $\cos 2\theta = 0$.
- [4] $2\theta = 90°$ donne $\sigma(\theta) = \tau_{xy}\sin 90° = +\tau_{xy}$ : c'est la direction de $\sigma_{\text{I}}$.
- [1] Résultat :

  $$\sigma_{\text{I}} = 29{,}1 \text{ MPa} \quad (\theta_p = 45°) \qquad \sigma_{\text{II}} = -29{,}1 \text{ MPa} \quad (135°)$$

::::

**Conclusion.** En cisaillement pur, les contraintes principales valent $\pm 29{,}1$ MPa, à 45° de l'axe : une traction de 29,1 MPa et une compression de 29,1 MPa.

:::

```python run
import math

TORQUE = 9879.0   # N·mm
DIAMETER = 12.0   # mm
SIGMA_X = 0.0     # MPa, no normal stress at the surface
SIGMA_Y = 0.0     # MPa


def fr(value, digits=1):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


tau_xy = 16 * TORQUE / (math.pi * DIAMETER ** 3)
centre = (SIGMA_X + SIGMA_Y) / 2
half_difference = (SIGMA_X - SIGMA_Y) / 2
radius = math.hypot(half_difference, tau_xy)
sigma_i = centre + radius
sigma_ii = centre - radius
theta_p = math.degrees(math.atan2(tau_xy, half_difference)) / 2
print(f"τxy = {fr(tau_xy)} MPa")
print(f"σI = {fr(sigma_i)} MPa, σII = {fr(sigma_ii)} MPa")
print(f"direction de σI : {fr(theta_p, 0)}° de l'axe")
```

![Cisaillement pur de l'arbre moteur (τxy = 29,1 MPa, σx = σy = 0) : cercle de Mohr exact centré à l'origine, rayon 29,1 MPa, X (0 ; 29,1) et Y (0 ; −29,1), σI = 29,1 MPa et σII = −29,1 MPa, 2θp = 90° sens horaire ; à droite, l'élément tourné de 45° est tiré à 29,1 MPa et comprimé à 29,1 MPa, flèches dans le sens réel](img/moh-cercle-ex2.svg)

**Sur le graphe.**

- **Cercle bleu.** Centré à l'origine, de rayon 29,1 MPa : X est en haut, Y en bas.
- **Arc vert.** De X à $\sigma_{\text{I}}$, 90° dans le sens horaire : la facette principale est à 45°.
- **Élément de droite.** Tourné de 45°, il est tiré selon une diagonale et comprimé selon l'autre.
- **Interprétation.** La torsion « pure » est, vue à 45°, une traction et une compression égales : la craie casse en hélice.

## Exercice 4 — La soudure en hélice d'un tube sous pression

**Difficulté : 3/5**

**Énoncé.** Un tube de diamètre $D = 500$ mm et d'épaisseur $e = 5$ mm est fabriqué en enroulant une tôle en hélice. La soudure fait 55° avec l'axe $\vec{x}$ du tube.

Sous la pression $p = 2$ MPa, les formules des réservoirs à paroi mince donnent $\sigma_x = p\,D/(4e) = 50$ MPa le long de l'axe et $\sigma_y = p\,D/(2e) = 100$ MPa sur le tour. Il n'y a pas de cisaillement : $\tau_{xy} = 0$.

La normale à la facette de la soudure fait $\theta = 55° + 90° = 145°$ avec $\vec{x}$. On admet pour la soudure 80 MPa en traction et 30 MPa en cisaillement.

1. Calculer $C$ et $R$, puis $\sigma$ et $\tau$ sur la facette de la soudure. La soudure est-elle admise ?
2. La surface intérieure est libre de cisaillement et l'on néglige la pression devant 100 MPa : la troisième contrainte principale vaut 0. Calculer le cisaillement maximal dans le plan, puis en tout point.

**Solution**

1. **Soudure.** $C = 75$ MPa et $R = 25$ MPa ; $2\theta = 290°$, d'où $\sigma \approx 66{,}4$ MPa et $\tau \approx -23{,}5$ MPa. C'est moins que 80 et 30 MPa : la soudure est admise.
2. **Cisaillement.** Dans le plan, $\tau_{\max,\,\text{plan}} = R = 25$ MPa ; avec $\sigma_1 = 100$, $\sigma_2 = 50$ et $\sigma_3 = 0$, $\tau_{\max} = (100 - 0)/2 = 50$ MPa, le double.

::: demonstration

**Données.** $\sigma_x = 50$ MPa ; $\sigma_y = 100$ MPa ; $\tau_{xy} = 0$ ; $\theta = 145°$ ; limites de la soudure 80 MPa et 30 MPa.

**On cherche.** $\sigma$ et $\tau$ sur la facette $\theta = 145°$, puis $\tau_{\max,\,\text{plan}}$ et $\tau_{\max}$.

**Raisonnement.** Démonstration directe : on applique les formules de la facette tournée, puis on range les trois contraintes principales pour tracer les trois cercles.

:::: calcul Contraintes sur la soudure en hélice
- [3] Avec $\tau_{xy} = 0$, les formules de la facette se réduisent à :

  $$\sigma = C + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta \qquad \tau = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta$$

- [2] Centre et demi-différence :

  $$C = \frac{50 + 100}{2} = 75 \text{ MPa} \qquad \frac{\sigma_x - \sigma_y}{2} = -25 \text{ MPa}$$

- [4] Avec $\tau_{xy} = 0$, $R = 25$ MPa et les directions $x$ et $y$ sont principales : $\sigma_{\text{I}} = 100$ MPa, $\sigma_{\text{II}} = 50$ MPa.
- [2] Facette de la soudure, $2\theta = 290°$ :

  $$\sigma = 75 - 25\cos 290° \approx 75 - 8{,}55 \approx 66{,}45 \text{ MPa} \qquad \tau = 25\sin 290° \approx -23{,}49 \text{ MPa}$$

- [4] $66{,}45 \leq 80$ MPa et $|\tau| = 23{,}49 \leq 30$ MPa : la soudure est admise.
- [4] Trois contraintes principales rangées : $\sigma_1 = 100$, $\sigma_2 = 50$, $\sigma_3 = 0$ MPa ; le plus grand cercle est celui de $(\sigma_1, \sigma_3)$.
- [1] Résultat, avec $\tau_{\max} = (100 - 0)/2$ :

  $$\sigma \approx 66{,}4 \text{ MPa} \qquad \tau \approx -23{,}5 \text{ MPa} \qquad \tau_{\max} = 50 \text{ MPa}$$

::::

**Conclusion.** La soudure porte $\sigma \approx 66{,}4$ MPa et $\tau \approx -23{,}5$ MPa : elle est admise. Le cisaillement maximal vaut 25 MPa dans le plan de la paroi, mais 50 MPa en tout, sur des facettes inclinées à 45° dans l'épaisseur.

:::

```python run
import math

PRESSURE = 2.0       # MPa
DIAMETER = 500.0     # mm
THICKNESS = 5.0      # mm
NORMAL_DEG = 145.0   # angle of the weld normal
WELD_TENSION = 80.0  # MPa
WELD_SHEAR = 30.0    # MPa


def fr(value, digits=0):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


sigma_x = PRESSURE * DIAMETER / (4 * THICKNESS)
sigma_y = PRESSURE * DIAMETER / (2 * THICKNESS)
centre = (sigma_x + sigma_y) / 2
half = (sigma_x - sigma_y) / 2
two_theta = math.radians(2 * NORMAL_DEG)
sigma = centre + half * math.cos(two_theta)
tau = -half * math.sin(two_theta)
print(f"σx = {fr(sigma_x)} MPa, σy = {fr(sigma_y)} MPa")
print(f"C = {fr(centre)} MPa, R = {fr(abs(half))} MPa")
print(f"soudure : σ = {fr(sigma, 1)} MPa, τ = {fr(tau, 1)} MPa")
accepted = sigma <= WELD_TENSION and abs(tau) <= WELD_SHEAR
print("soudure admise" if accepted else "soudure refusée")
principal = sorted((sigma_x, sigma_y, 0.0), reverse=True)
tau_max = (principal[0] - principal[2]) / 2
print(f"τ max plan = {fr(abs(half))} MPa, τ max = {fr(tau_max)} MPa")
```

![Exercice 4 : les trois cercles de Mohr exacts de la paroi du tube (même échelle sur σ et τ, τ vers le haut) : σ1 = 100, σ2 = 50, σ3 = 0 MPa ; cercle du plan de la paroi de centre 75 et de rayon 25 (bleu) ; grand cercle (σ1, σ3) de centre 50 et de rayon 50 (gris) ; point W de la soudure (66,4 ; −23,5) à 290° de X, sens horaire ; τmax = 50 MPa en haut du grand cercle](img/moh-soudure.svg)

**Sur le graphe.**

- **Cercle bleu.** Le plan de la paroi : toutes les facettes perpendiculaires à la paroi, dont celle de la soudure, le point $W$.
- **Point W.** 66,4 MPa et $-23{,}5$ MPa, sous les limites de la soudure.
- **Grand cercle gris.** Les facettes inclinées dans l'épaisseur : 50 MPa de cisaillement, le double du plan.
- **Interprétation.** Pour une paroi dont les deux contraintes sont de même signe, le cisaillement maximal sort du plan : il faut tracer les trois cercles.

## Exercice 5 — Orienter un joint collé

**Difficulté : 4/5**

**Énoncé.** Deux pièces seront assemblées par un joint collé en biseau qui passe par le point $M$. Au point $M$, le calcul donne $\sigma_x = 40$ MPa, $\sigma_y = -60$ MPa et $\tau_{xy} = -30$ MPa.

La colle résiste mal à l'arrachement : on veut que le joint ne soit jamais tendu ($\sigma \leq 0$), et de préférence peu cisaillé. On repère la normale au joint par son angle $\theta$ avec $\vec{x}$.

1. Calculer $C$, $R$, $\sigma_{\text{I}}$, $\sigma_{\text{II}}$ et l'angle $\theta_p$ de $\sigma_{\text{I}}$, en prenant garde au signe de $\tau_{xy}$.
2. Pour quelles orientations $\theta$ (entre 0 et 180°) le joint est-il comprimé ou non chargé en traction ?
3. Dans cet intervalle, quelle orientation choisir ? Que valent alors $\sigma$ et $\tau$ ?

**Solution**

1. **Cercle.** $C = -10$ MPa et $R = \sqrt{50^2 + 30^2} \approx 58{,}31$ MPa ; $\sigma_{\text{I}} \approx 48{,}31$ MPa, $\sigma_{\text{II}} \approx -68{,}31$ MPa ; $2\theta_p \approx -30{,}96°$, donc $\theta_p \approx -15{,}48°$.
2. **Joint non tendu.** $\sigma(\theta) = C + R\cos(2\theta - 2\theta_p) \leq 0$ pour $\theta$ entre $24{,}58°$ et $124{,}46°$ ; aux deux bornes, $\sigma = 0$ et $|\tau| \approx 57{,}45$ MPa.
3. **Choix.** Au milieu, $\theta = \theta_p + 90° \approx 74{,}52°$ : $\sigma = \sigma_{\text{II}} \approx -68{,}31$ MPa et $\tau = 0$, le joint est comprimé sans glissement.

::: demonstration

**Données.** $\sigma_x = 40$ MPa ; $\sigma_y = -60$ MPa ; $\tau_{xy} = -30$ MPa.

**On cherche.** $C$, $R$, $\theta_p$, l'intervalle des $\theta$ où $\sigma(\theta) \leq 0$, puis l'orientation sans cisaillement.

**Raisonnement.** Démonstration directe : on écrit $\sigma(\theta)$ sous la forme $C + R\cos(2\theta - 2\theta_p)$, on résout l'inéquation sur le cosinus, puis on lit le point $P_2$ du cercle.

:::: calcul Orientation d'un joint collé
- [3] Centre, demi-différence et rayon, en symboles :

  $$C = \frac{\sigma_x + \sigma_y}{2} \qquad a = \frac{\sigma_x - \sigma_y}{2} \qquad R = \sqrt{a^2 + \tau_{xy}^2}$$

- [3] Avec $a = R\cos 2\theta_p$ et $\tau_{xy} = R\sin 2\theta_p$, la formule d'addition du cosinus donne :

  $$\sigma(\theta) = C + a\cos 2\theta + \tau_{xy}\sin 2\theta = C + R\cos\left(2\theta - 2\theta_p\right)$$

- [4] La condition $\sigma \leq 0$ devient $\cos(2\theta - 2\theta_p) \leq -C/R$.
- [2] Application numérique :

  $$C = \frac{40 - 60}{2} = -10 \text{ MPa} \qquad a = \frac{40 + 60}{2} = 50 \text{ MPa} \qquad R = \sqrt{50^2 + 30^2} \approx 58{,}31 \text{ MPa}$$

- [4] $\tau_{xy} < 0$ et $a > 0$ : $2\theta_p$ est négatif, $2\theta_p = -\arctan(60/100) \approx -30{,}96°$ ; $\sigma_{\text{I}} = C + R \approx 48{,}31$ MPa et $\sigma_{\text{II}} = C - R \approx -68{,}31$ MPa.
- [4] $-C/R \approx 0{,}171\,5$ : $2\theta - 2\theta_p$ est entre $80{,}13°$ et $360° - 80{,}13°$.
- [4] On ajoute $2\theta_p \approx -30{,}96°$ et on divise par 2 : $\theta$ entre $24{,}58°$ et $124{,}46°$. Aux bornes, $|\tau| = R\sin 80{,}13° \approx 57{,}45$ MPa.
- [4] Au milieu de l'intervalle, $2\theta - 2\theta_p = 180°$ : $\theta = \theta_p + 90° \approx 74{,}52°$, $\sigma = C - R = \sigma_{\text{II}}$ et $\tau = 0$.
- [1] Résultat :

  $$24{,}58° \leq \theta \leq 124{,}46° \qquad \theta = 74{,}52° : \sigma \approx -68{,}31 \text{ MPa}, \ \tau = 0$$

::::

**Conclusion.** $\sigma_{\text{I}} \approx 48{,}31$ MPa et $\sigma_{\text{II}} \approx -68{,}31$ MPa ; le joint n'est pas tendu pour $\theta$ entre 24,58° et 124,46°. On l'oriente à $\theta \approx 74{,}52°$, sur la direction principale de $\sigma_{\text{II}}$ : comprimé à 68,31 MPa, sans cisaillement.

:::

```python run
import math

SIGMA_X = 40.0    # MPa
SIGMA_Y = -60.0   # MPa
TAU_XY = -30.0    # MPa


def fr(value, digits=0):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


def stresses(theta_deg):
    two = math.radians(2 * theta_deg)
    half = (SIGMA_X - SIGMA_Y) / 2
    middle = (SIGMA_X + SIGMA_Y) / 2
    sigma = middle + half * math.cos(two) + TAU_XY * math.sin(two)
    tau = -half * math.sin(two) + TAU_XY * math.cos(two)
    return sigma, tau


centre = (SIGMA_X + SIGMA_Y) / 2
radius = math.hypot((SIGMA_X - SIGMA_Y) / 2, TAU_XY)
theta_p = math.degrees(math.atan2(2 * TAU_XY, SIGMA_X - SIGMA_Y)) / 2
print(f"C = {fr(centre)} MPa, R = {fr(radius, 2)} MPa")
print(f"θp = {fr(theta_p, 2)}°")
print(f"σI = {fr(centre + radius, 2)} MPa")
print(f"σII = {fr(centre - radius, 2)} MPa")
half_width = math.degrees(math.acos(-centre / radius))
low = (2 * theta_p + half_width) / 2
high = (2 * theta_p - half_width) / 2 + 180
print(f"joint non tendu de {fr(low, 2)}° à {fr(high, 2)}°")
sigma, tau = stresses(low)
print(f"aux bornes : σ = {fr(abs(sigma), 2)}, |τ| = {fr(abs(tau), 2)} MPa")
best = theta_p + 90
sigma, tau = stresses(best)
print(f"θ = {fr(best, 2)}° : σ = {fr(sigma, 2)}, |τ| = {fr(abs(tau), 2)} MPa")
```

![Exercice 5 : cercle de Mohr exact de l'état σx = 40, σy = −60, τxy = −30 MPa (même échelle sur σ et τ, τ vers le haut) : centre C (−10 ; 0), rayon 58,31 MPa ; X (40 ; −30) ; σI = 48,31 et σII = −68,31 MPa ; arc rouge épais des facettes tendues (σ > 0), arc bleu des facettes non tendues ; points Z1 et Z2 où le cercle coupe l'axe τ (σ = 0, |τ| = 57,45 MPa), pour θ = 24,58° et 124,46° ; point P2 choisi pour θ = 74,52°](img/moh-joint.svg)

**Sur le graphe.**

- **Arc rouge.** Les facettes tendues, à éviter pour la colle.
- **Points Z1 et Z2.** Les bornes de l'intervalle : $\sigma = 0$ mais 57,45 MPa de cisaillement.
- **Point P2.** Le joint orienté à 74,52° : comprimé à 68,31 MPa, sans glissement.
- **Interprétation.** Sur le cercle, on choisit la facette d'un coup d'œil : la plus à gauche est la plus comprimée et ne glisse pas.

## Exercice 6 — Le défaut de l'arbre du treuil

**Difficulté : 4/5**

Au contrôle, on découvre au point A de l'arbre du treuil un petit défaut allongé, un repli de forge. Sur la surface, il fait l'angle de 150° avec l'axe : la normale à son plan fait $\theta = 60°$ avec $\vec{x}$. L'état en A est celui de l'exemple travaillé : $\sigma_x = 41{,}1$ MPa, $\sigma_y = 0$, $\tau_{xy} = 27{,}4$ MPa.

![Exercice 6, montage : à gauche, l'arbre du treuil (d = 45 mm) entre ses paliers, tambour au milieu, câble F = 4 905 N, couple M_t = 490,5 N·m venu du réducteur à gauche, point A en bas de la section juste à gauche du milieu, côté réducteur ; à droite, la surface autour de A vue de dessous, avec x le long de l'axe et y la direction circonférentielle : un défaut allongé fait 150° avec x, sa facette a pour normale n à θ = 60° de x](img/moh-montage.svg)

1. Écrire les trois contraintes principales $\sigma_1 \ge \sigma_2 \ge \sigma_3$ en A et le cisaillement maximal.
2. Calculer $\sigma$ et $\tau$ sur la facette du défaut. Le défaut est-il ouvert (tiré) ou refermé (comprimé) ?
3. Placer le point D de cette facette sur le cercle de Mohr.
4. Quelle orientation serait la plus dangereuse pour un défaut ?

**Solution**

1. **Principales.** $\sigma_1 = 54{,}8$ MPa, $\sigma_2 = 0$, $\sigma_3 = -13{,}7$ MPa ; $\tau_{\max} = (54{,}8 + 13{,}7)/2 \approx 34{,}3$ MPa.
2. **Facette du défaut.** $\sigma \approx 34{,}0$ MPa et $\tau \approx -31{,}5$ MPa : le défaut est tiré (ouvert) et cisaillé.
3. **Point D.** $D(34{,}0\,;\,-31{,}5)$, à $2\theta = 120°$ de X dans le sens horaire.
4. **Pire orientation.** Un défaut perpendiculaire à $\sigma_1$ : sa normale serait à $\theta_p = 26{,}6°$, il serait tiré à 54,8 MPa sans glissement.

::: demonstration

**Données.** $\sigma_x = 41{,}12$ MPa ; $\sigma_y = 0$ ; $\tau_{xy} = 27{,}41$ MPa ; facette du défaut $\theta = 60°$ ; surface libre : 3e contrainte principale nulle.

**On cherche.** $\sigma_1$, $\sigma_2$, $\sigma_3$, $\tau_{\max}$, puis $\sigma$ et $\tau$ sur la facette $\theta = 60°$.

**Raisonnement.** Démonstration directe : le cercle de Mohr donne les contraintes principales, puis les formules en $2\theta$ donnent la facette du défaut.

:::: calcul Contraintes principales et facette du défaut
- [3] Centre et rayon du cercle du plan $(\vec{x}, \vec{y})$, avec $\sigma_y = 0$ :

  $$C = \frac{\sigma_x}{2} \qquad R = \sqrt{\left(\frac{\sigma_x}{2}\right)^2 + \tau_{xy}^2}$$

- [2] Application numérique :

  $$C = \frac{41{,}12}{2} = 20{,}56 \text{ MPa} \qquad R = \sqrt{20{,}56^2 + 27{,}41^2} \approx 34{,}27 \text{ MPa}$$

- [4] $\sigma_{\text{I}} = C + R \approx 54{,}83$ MPa et $\sigma_{\text{II}} = C - R \approx -13{,}71$ MPa ; avec 0, on range dans l'ordre décroissant.
- [2] Cisaillement maximal, sur le plus grand cercle, moitié de l'écart entre $\sigma_1$ et $\sigma_3$ :

  $$\tau_{\max} = \frac{54{,}83 + 13{,}71}{2} \approx 34{,}27 \text{ MPa}$$

- [2] Facette du défaut : $2\theta = 120°$, avec $\cos 120° = -0{,}5$ et $\sin 120° \approx 0{,}866$, dans la fonction $\sigma(\theta)$ :

  $$\sigma = 20{,}56 + 20{,}56 \times (-0{,}5) + 27{,}41 \times 0{,}866$$

- [4] On calcule les trois termes : $20{,}56 - 10{,}28 + 23{,}74 \approx 34{,}0$ MPa.
- [2] Dans la fonction $\tau(\theta)$ :

  $$\tau = -20{,}56 \times 0{,}866 + 27{,}41 \times (-0{,}5)$$

- [4] On calcule les deux termes : $-17{,}81 - 13{,}71 \approx -31{,}5$ MPa.
- [1] Résultat :

  $$\sigma_1 \approx 54{,}8 \text{ MPa} \quad \sigma_2 = 0 \quad \sigma_3 \approx -13{,}7 \text{ MPa} \quad \tau_{\max} \approx 34{,}3 \text{ MPa} \quad D(34{,}0\,;\,-31{,}5)$$

::::

Contrôle sur le cercle : le point D doit être à la distance $R$ du centre.

$$\sqrt{(34{,}02 - 20{,}56)^2 + 31{,}51^2} \approx 34{,}27 \text{ MPa} = R$$

**Conclusion.** En A, $\sigma_1 \approx 54{,}8$ MPa, $\sigma_2 = 0$, $\sigma_3 \approx -13{,}7$ MPa et $\tau_{\max} \approx 34{,}3$ MPa ; le défaut porte $\sigma \approx 34{,}0$ MPa (il est ouvert) et $\tau \approx -31{,}5$ MPa.

:::

```python run
import math

SIGMA_X = 41.12   # MPa, bending at A
SIGMA_Y = 0.0     # MPa
TAU_XY = 27.41    # MPa, torsion at A
SIGMA_Z = 0.0     # MPa, free surface: third principal stress
THETA_DEFECT = 60.0  # degrees, normal of the defect facet


def fr(value, digits=1):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


centre = (SIGMA_X + SIGMA_Y) / 2
half_difference = (SIGMA_X - SIGMA_Y) / 2
radius = math.hypot(half_difference, TAU_XY)
principal = (centre + radius, SIGMA_Z, centre - radius)
sigma_1, sigma_2, sigma_3 = sorted(principal, reverse=True)
tau_max = (sigma_1 - sigma_3) / 2
two_theta = math.radians(2 * THETA_DEFECT)
sigma_d = (centre + half_difference * math.cos(two_theta)
           + TAU_XY * math.sin(two_theta))
tau_d = -half_difference * math.sin(two_theta) + TAU_XY * math.cos(two_theta)
theta_p = math.degrees(math.atan2(TAU_XY, half_difference)) / 2
print(f"σ1 = {fr(sigma_1)} MPa, σ2 = {fr(sigma_2, 0)},"
      f" σ3 = {fr(sigma_3)} MPa")
print(f"τ max = {fr(tau_max)} MPa")
print(f"défaut : σ = {fr(sigma_d)} MPa, τ = {fr(tau_d)} MPa")
print(f"direction de σ1 : {fr(theta_p)}° de l'axe")
```

![Les trois cercles de Mohr exacts du point A : σ1 = 54,8 MPa, σ2 = 0, σ3 = −13,7 MPa ; le grand cercle (σ1, σ3), de centre 20,6 et de rayon 34,3 MPa, est celui du plan (x, y) ; X (41,1 ; 27,4) ; facette du défaut θ = 60° : point D (34 ; −31,5), à 120° de X, sens horaire ; τ max absolu = 34,3 MPa](img/moh-cercles-ex3.svg)

**Sur le graphe.**

- **Grand cercle bleu.** C'est le cercle du plan $(\vec{x}, \vec{y})$, de $\sigma_3 = -13{,}7$ à $\sigma_1 = 54{,}8$ MPa : il contient les deux autres.
- **Cercles vert et orange.** Ce sont les facettes inclinées sur $\vec{z}$. Le vert (de 0 à $\sigma_1$) contient la direction de $\sigma_3$, l'orange (de $\sigma_3$ à 0) celle de $\sigma_1$. Leurs glissements restent plus petits.
- **Point rouge D.** À 120° de X dans le sens horaire, pour une facette tournée de 60° : $\sigma \approx 34{,}0$ MPa, $\tau \approx -31{,}5$ MPa.
- **Interprétation.** Le défaut est ouvert à 62 % de $\sigma_1$ et cisaillé presque au maximum : il faut le faire expertiser.

**Décision : en A, on retient $\sigma_1 \approx 54{,}8$ MPa, $\sigma_3 \approx -13{,}7$ MPa et $\tau_{\max} \approx 34{,}3$ MPa ; le défaut à 60° est ouvert ($\sigma \approx 34{,}0$ MPa) : on remplace l'arbre ou on fait expertiser le défaut. La vérification de l'arbre sain se fait avec ces valeurs dans le cours des critères : $\sigma_1 - \sigma_3 = 68{,}5$ MPa est la contrainte équivalente de Tresca.**

## Exercice 7 — L'arbre d'hélice d'un bateau de travail (exercice pivot : trouver le point critique d'un arbre poussé, fléchi et tordu)

**Difficulté : 5/5**

**Énoncé.** L'arbre d'hélice d'un bateau de travail est plein, en acier S235.

Au droit du palier arrière, la section la plus chargée porte trois efforts :

- la poussée de l'hélice, qui comprime l'arbre : $N = -12$ kN ;
- le poids de l'hélice en porte-à-faux, qui tend le haut de l'arbre et comprime le bas : $M_f = 150$ N·m ;
- le couple du moteur : $M_t = 600$ N·m.

On compare le cisaillement maximal à la résistance pratique au glissement du S235 avec $s = 3$, $R_{pg} \approx 39{,}2$ MPa.

On repère par $x$ l'axe de l'arbre et par $y$ la direction tangente à la surface. Au point du haut ($H$) et au point du bas ($A$) de la section, la surface est libre : $\sigma_y = 0$, et la troisième contrainte principale est nulle.

1. Pour $d = 40$ mm, calculer $\sigma_x$ en $H$ et en $A$, puis $\tau_{xy}$.
2. Tracer le cercle de Mohr de chaque point ; en déduire $\sigma_{\text{I}}$, $\sigma_{\text{II}}$ et le cisaillement maximal. Quel est le point critique ?
3. L'arbre de 40 mm convient-il ? Reprendre le point critique avec $d = 45$ mm.

![Exercice 7 : arbre d'hélice d'un bateau de travail, vue de côté (y vers le haut) : moteur à gauche, arbre plein, de diamètre d, palier avant, palier arrière, hélice en porte-à-faux à droite ; la poussée de l'hélice comprime l'arbre, N = −12 kN ; le poids de l'hélice fléchit l'arbre, M_f = 150 N·m au palier arrière ; le moteur donne M_t = 600 N·m ; dans la section du palier arrière, point H en haut (fibre tendue par la flexion) et point A en bas (fibre comprimée)](img/moh-helice.svg)

**Rappel.** [Flexion composée et flexion déviée](flexion-traction-deviee.md) : les contraintes normales s'additionnent, $\sigma = N/S \pm |M_f|/W_{el}$ sur les fibres extrêmes, avec $W_{el} = \pi d^3/32$ pour un arbre plein.

**Rappel.** [Torsion des arbres circulaires](../fil-1-bases/torsion.md) : en surface, $\tau = 16\,M_t/(\pi d^3)$ ; pour le S235 avec $s = 3$, la résistance pratique au glissement vaut $R_{pg} \approx 39{,}2$ MPa.

**Solution**

1. **Contraintes, $d = 40$ mm.** $N/S \approx -9{,}55$ MPa, $M_f/W_{el} \approx 23{,}87$ MPa : $\sigma_x \approx 14{,}32$ MPa en $H$ et $-33{,}42$ MPa en $A$ ; $\tau_{xy} \approx 47{,}75$ MPa partout sur la surface.
2. **Cercles.** En $H$ : $C \approx 7{,}16$, $R \approx 48{,}28$ MPa. En $A$ : $C \approx -16{,}71$, $R \approx 50{,}59$ MPa, $\sigma_{\text{I}} \approx 33{,}88$ et $\sigma_{\text{II}} \approx -67{,}30$ MPa. Les deux contraintes sont de signes contraires, donc $\tau_{\max} = R$ : le point critique est $A$, la fibre où compression et flexion s'ajoutent.
3. **Diamètre.** En $A$, $50{,}59 > 39{,}2$ MPa : 40 mm ne convient pas. Avec 45 mm : $\sigma_x \approx -24{,}31$ MPa, $\tau_{xy} \approx 33{,}53$ MPa et $\tau_{\max} \approx 35{,}67$ MPa, sous $R_{pg}$.

**Décision : on retient l'arbre de 45 mm. Le point critique est le bas de l'arbre au palier arrière ; il y travaille à 35,67 MPa de cisaillement pour 39,2 MPa admissibles. Ce calcul est statique : l'arbre tourne, il reste à le vérifier en fatigue.**

::: demonstration

**Données.** $N = -12\,000$ N ; $M_f = 150\,000$ N·mm ; $M_t = 600\,000$ N·mm ; $d = 40$ puis 45 mm ; $\sigma_y = 0$ ; $R_{pg} \approx 39{,}2$ MPa.

**On cherche.** $\sigma_x$ et $\tau_{xy}$ en $H$ et en $A$, les cercles de Mohr, $\tau_{\max}$ au point critique pour les deux diamètres.

**Raisonnement.** Démonstration directe : la superposition donne $\sigma_x$ et $\tau_{xy}$ en chaque point, et le cercle de Mohr les contraintes principales. Avec 0 comme troisième contrainte principale, on range les trois valeurs pour trouver $\tau_{\max}$.

:::: calcul Point critique de l'arbre d'hélice
- [3] Aux points $H$ (signe $+$) et $A$ (signe $-$), les contraintes s'écrivent :

  $$\sigma_x = \frac{N}{S} \pm \frac{M_f}{W_{el}} \qquad \tau_{xy} = \frac{16\,M_t}{\pi d^3}$$

- [3] En chaque point, avec $\sigma_y = 0$ :

  $$C = \frac{\sigma_x}{2} \qquad R = \sqrt{\left(\frac{\sigma_x}{2}\right)^2 + \tau_{xy}^2}$$

- [4] L'effort tranchant, dû au poids de l'hélice, donne une contrainte nulle en haut et en bas de la section.
- [2] Pour $d = 40$ mm, $S = \pi d^2/4 \approx 1\,256{,}6$ mm² et $W_{el} = \pi d^3/32 \approx 6\,283{,}2$ mm³ :

  $$\frac{N}{S} \approx \frac{-12\,000}{1\,256{,}6} \approx -9{,}55 \text{ MPa} \qquad \frac{M_f}{W_{el}} \approx \frac{150\,000}{6\,283{,}2} \approx 23{,}87 \text{ MPa}$$

- [4] En $H$, la flexion tend : $\sigma_x \approx -9{,}55 + 23{,}87 \approx 14{,}32$ MPa. En $A$, elle comprime : $\sigma_x \approx -9{,}55 - 23{,}87 \approx -33{,}42$ MPa.
- [4] Torsion : $\tau_{xy} = 16 \times 600\,000/(\pi \times 40^3) \approx 47{,}75$ MPa.
- [2] Au point $A$ :

  $$C \approx -16{,}71 \text{ MPa} \qquad R \approx \sqrt{16{,}71^2 + 47{,}75^2} \approx 50{,}59 \text{ MPa}$$

- [4] $\sigma_{\text{I}} = C + R \approx 33{,}88$ MPa et $\sigma_{\text{II}} = C - R \approx -67{,}30$ MPa ; rangées avec 0 : $\sigma_1 \approx 33{,}88$, $\sigma_2 = 0$, $\sigma_3 \approx -67{,}30$, donc $\tau_{\max} = (\sigma_1 - \sigma_3)/2 = R \approx 50{,}59$ MPa.
- [4] Au point $H$, de même : $C \approx 7{,}16$ MPa et $R = \sqrt{7{,}16^2 + 47{,}75^2} \approx 48{,}28$ MPa, plus petit : $A$ est critique.
- [4] Pour $d = 45$ mm : $N/S \approx -7{,}55$ et $M_f/W_{el} \approx 16{,}77$ MPa, d'où $\sigma_x \approx -24{,}31$ MPa en $A$ ; $\tau_{xy} \approx 33{,}53$ MPa ; $R = \sqrt{12{,}16^2 + 33{,}53^2} \approx 35{,}67$ MPa.
- [1] Résultat :

  $$\tau_{\max}(40 \text{ mm}) \approx 50{,}59 \text{ MPa} > R_{pg} \qquad \tau_{\max}(45 \text{ mm}) \approx 35{,}67 \text{ MPa} \leq R_{pg}$$

::::

**Conclusion.** Le point critique est $A$, en bas de l'arbre au palier arrière, où la poussée et la flexion compriment ensemble. Avec 40 mm, $\tau_{\max} \approx 50{,}59$ MPa dépasse $R_{pg} \approx 39{,}2$ MPa.

Avec 45 mm, $\tau_{\max} \approx 35{,}67$ MPa : l'arbre convient.

:::

```python run
import math

THRUST = -12_000.0      # N, compression
BENDING = 150_000.0     # N·mm
TORQUE = 600_000.0      # N·mm
SHEAR_LIMIT = 117.5 / 3  # MPa, S235 steel, safety factor 3
DIAMETERS = (40.0, 45.0)  # mm


def fr(value, digits=0):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",").replace("-", "−")


def mohr(sigma_x, tau_xy):
    centre = sigma_x / 2
    radius = math.hypot(sigma_x / 2, tau_xy)
    principal = sorted((centre + radius, centre - radius, 0.0), reverse=True)
    return centre, radius, (principal[0] - principal[2]) / 2


print(f"Rpg = {fr(SHEAR_LIMIT, 1)} MPa")
for d in DIAMETERS:
    area = math.pi * d ** 2 / 4
    modulus = math.pi * d ** 3 / 32
    tau = 16 * TORQUE / (math.pi * d ** 3)
    for name, sign in (("H, haut", 1), ("A, bas", -1)):
        sigma_x = THRUST / area + sign * BENDING / modulus
        centre, radius, tau_max = mohr(sigma_x, tau)
        print(f"d = {fr(d)} mm, {name} (contraintes en MPa) :")
        print(f"  σx = {fr(sigma_x, 2)}, τxy = {fr(tau, 2)}")
        print(f"  C = {fr(centre, 2)}, R = {fr(radius, 2)},"
              f" τmax = {fr(tau_max, 2)}")
```

![Exercice 7 : cercles de Mohr exacts du point A, en bas de l'arbre d'hélice (même échelle sur σ et τ, τ vers le haut) : pour d = 40 mm (rouge), centre −16,71 et rayon 50,59 MPa, X (−33,42 ; 47,75) ; pour d = 45 mm (bleu), centre −12,16 et rayon 35,67 MPa, X (−24,31 ; 33,53) ; droites τ = ±39,2 MPa (R_pg) en tirets : le cercle de 40 mm les dépasse, celui de 45 mm reste entre elles](img/moh-helice-cercles.svg)

**Sur le graphe.**

- **Cercle rouge.** Avec 40 mm, le haut du cercle monte à 50,59 MPa, au-dessus de $R_{pg}$.
- **Cercle bleu.** Avec 45 mm, il culmine à 35,67 MPa, sous la droite de 39,2 MPa.
- **Interprétation.** Le cercle passe de part et d'autre de l'origine : son rayon est le cisaillement maximal, que l'on compare directement à $R_{pg}$.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une facette tourne de 20° dans le sens trigonométrique. De combien tourne son point sur le cercle, et dans quel sens ?
2. Un état plan a pour centre 10 MPa et pour rayon 50 MPa. Quelles sont ses deux contraintes principales ?
3. Une paroi porte 120 MPa sur le tour et 60 MPa en long, sans glissement. La troisième contrainte principale vaut 0. Quel est le cisaillement maximal ?
4. Une tige est tirée à 200 MPa, sans autre effort. Quel est le plus grand glissement, et sur quelle coupe ?
5. Cette question vient du cours sur la flexion et la torsion des arbres. En quels points de la section d'un arbre plein la contrainte de torsion est-elle la plus forte ?

**Solution**

1. **40°, dans le sens horaire**, avec la convention de ce cours. À revoir : [Le cercle de Mohr](#le-cercle-de-mohr).
2. **60 MPa et −40 MPa.** On ajoute, puis on retranche le rayon. À revoir : [Les contraintes principales](#les-contraintes-principales-les-valeurs-propres-du-tenseur).
3. **60 MPa.** On prend la moitié de l'écart entre 120 et 0, pas entre 120 et 60. À revoir : [Le cisaillement maximal](#le-cisaillement-maximal).
4. **100 MPa, sur les coupes à 45° de l'axe.** Le cercle va de 0 à 200 MPa. À revoir : [La contrainte sur une facette tournée de θ](#la-contrainte-sur-une-facette-tournee-de).
5. **Sur tout le tour**, à la surface. La flexion désigne ensuite les deux points les plus chargés. À revoir : [flexion et torsion des arbres](flexion-torsion-arbres.md#le-point-le-plus-sollicite).

## L'essentiel

- En un point, la contrainte dépend de la facette ; le tenseur des contraintes, symétrique, les donne toutes :
  - $\boldsymbol{\vec{T} = \overline{\overline{\sigma}}\,\vec{n} = \sigma\,\vec{n} + \tau\,\vec{t}}$
- Sur la facette tournée de $\theta$, les contraintes dépendent de l'angle double :
  - $\boldsymbol{\sigma = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta}$
  - $\boldsymbol{\tau = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta}$
- Les contraintes principales sont les valeurs propres du tenseur :
  - $\boldsymbol{\sigma_{\text{I, II}} = \frac{\sigma_x + \sigma_y}{2} \pm R}$
  - $\boldsymbol{R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}}$
  - $\boldsymbol{\tan 2\theta_p = \frac{2\,\tau_{xy}}{\sigma_x - \sigma_y}}$
- Cercle de Mohr : $X(\sigma_x\,;\,\tau_{xy})$ et $Y(\sigma_y\,;\,-\tau_{xy})$ opposés ; facette $+\theta$, point $2\theta$ dans le sens horaire ($\tau$ vers le haut).
- Le cisaillement maximal se lit sur le plus grand des trois cercles :
  - $\boldsymbol{\tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}}$
- La troisième contrainte principale compte, même quand elle vaut 0.
- Image mentale : la facette tourne, son point fait le tour du cercle deux fois plus vite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire l'état de contrainte en un point | tenseur symétrique, $\vec{T} = \overline{\overline{\sigma}}\,\vec{n}$ | Les formules |
| Trouver la contrainte sur une facette inclinée | formules en $2\theta$ | Les formules |
| Trouver les contraintes principales | $C \pm R$, valeurs propres | Exemple travaillé |
| Trouver les directions principales | $\tan 2\theta_p = 2\tau_{xy}/(\sigma_x - \sigma_y)$ | Exemple travaillé |
| Tracer le cercle de Mohr | $X(\sigma_x\,;\,\tau_{xy})$, $Y(\sigma_y\,;\,-\tau_{xy})$, centre $C$ | Les formules |
| Trouver le cisaillement maximal | $(\sigma_1 - \sigma_3)/2$ sur trois cercles | Exercice 6 |
| Comprendre une rupture à 45° | cisaillement pur, $\sigma_{\text{I, II}} = \pm\tau$ | Exercice 3 |
| Lire les contraintes principales d'un état donné | $C \pm R$, $\tan 2\theta_p = 2\tau_{xy}/(\sigma_x - \sigma_y)$ | Exercice 1 |
| Calculer les contraintes sur une soudure inclinée | $\sigma(\theta)$ et $\tau(\theta)$, puis les trois cercles | Exercice 4 |
| Orienter une facette pour qu'elle ne soit pas tendue | $\sigma(\theta) = C + R\cos(2\theta - 2\theta_p) \leq 0$ | Exercice 5 |
| Trouver le point critique d'un arbre poussé, fléchi et tordu | $\sigma_x = N/S \pm M_f/W_{el}$, puis $\tau_{\max} = R \leq R_{pg}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : vecteur contrainte (p. 11-12), contraintes principales (p. 18), cercles de Mohr (p. 19-20).
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : contraintes principales et cisaillement maximal d'un arbre fléchi et tordu (p. 48).
- [France compétences — fiche RNCP38977, licence Mécanique](https://www.francecompetences.fr/recherche/rncp/38977/) : compétences de la licence.

## Vidéos et liens

- [Vidéo — François Louvet : étude des contraintes, cercle de Mohr (1/4)](https://www.youtube.com/watch?v=wjiRhYYs30s)
- [Vidéo — François Bastianelli : les cercles de Mohr](https://www.youtube.com/watch?v=zLxrZwKstfg)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
