---
id: Timmy-MAT-GEO-CPAR-001
titre: Courbes paramétrées (F411) : trajectoires, longueur, courbure
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, F411, courbe paramétrée, coordonnées polaires, longueur d'arc, courbure, torsion, hélice, CAO, FAO]
ordre: 10
resume: Décrire une trajectoire par un point qui bouge, calculer sa vitesse et sa longueur, mesurer à quel point elle tourne (courbure) pour choisir un rayon de fraise ou de galet, et suivre une hélice en interpolation hélicoïdale.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F411 (S4)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [dérivées et différentielles (F111)](../fil-1-linearite/derivees-differentielles.md) (fil 1) · [calcul intégral (F211)](../fil-1-linearite/calcul-integral.md) (fil 1) · [algèbre linéaire (F212)](algebre-lineaire.md) · **Sert à** : CAO (profils, raccordements), FAO (trajectoires d'outil, interpolation hélicoïdale), cames, métrologie de forme

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources de mathématiques « Mathématiques appliquées et outils scientifiques » de deuxième année, au service de la fabrication (trajectoires d'outil en FAO) ; repère : fiche F411 (courbes paramétrées : vecteur vitesse, longueur d'arc, coordonnées polaires, courbure, courbes de l'espace) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Une courbe décrite par un point qui bouge

Jusqu'ici, une courbe était le graphe d'une fonction : à chaque $x$, une seule hauteur $y = f(x)$. Beaucoup de formes de l'atelier ne s'écrivent pas ainsi. Le contour d'une poche elliptique revient sur lui-même : au-dessus d'un même $x$, il y a deux points. Une hélice de filetage tourne autour d'un axe et monte en même temps.

On change de point de vue : on regarde un **point qui se déplace**, comme le centre d'une fraise qui suit sa trajectoire. À chaque instant $t$, le point a une position :

$$M(t) = \big(x(t) \,;\, y(t)\big)$$

Les deux coordonnées sont deux fonctions ordinaires du même **paramètre** $t$. C'est une **courbe paramétrée**. Le paramètre est souvent un temps, mais pas toujours : ce peut être un angle, ou n'importe quel nombre qui fait avancer le point.

::: facile
On regarde un point qui bouge, comme le centre d'une fraise.
À chaque instant $t$, le point a 2 coordonnées.
Ces 2 coordonnées dépendent de $t$.
Le nombre $t$ s'appelle le **paramètre**.
La trace du point est une **courbe paramétrée**.
:::

## La vitesse : une flèche tangente

Si on dérive chaque coordonnée, on obtient le **vecteur vitesse** :

$$\vec{v}(t) = \big(x'(t) \,;\, y'(t)\big)$$

<!-- zone-niveau vitesse-tangente : Terminale → BAC+2 -->
::: niveau Terminale
C'est le vecteur vitesse de la physique-chimie de Terminale : la dérivée du vecteur position. Il est **tangent** à la trajectoire et pointe dans le sens du mouvement (dessin 1). Sur l'ellipse, $x'(t) = -40\sin t$ et $y'(t) = 20\cos t$ : en $t = 0$, $\vec{v} = (0 \,; 20)$, vertical, tangent au bout droit.

Sa norme $\|\vec{v}\| = \sqrt{x'(t)^2 + y'(t)^2}$ est la vitesse au sens courant, celle que la machine appelle l'**avance** : elle vaut 20 en $t = 0$.
:::

::: niveau BAC+1
Il est **tangent** à la trajectoire et pointe dans le sens du mouvement (dessin 1), comme la vitesse instantanée de la cinématique. Sur l'ellipse, $\vec{v}(0) = (0 \,; 20)$ et $\vec{v}(\pi/2) = (-40 \,; 0)$ : le point va deux fois plus vite au milieu du grand côté qu'au bout.

Sa norme $\|\vec{v}\|$ est la vitesse au sens courant, celle que la machine appelle l'**avance** ; sur l'ellipse, elle varie de 20 à 40.
:::

::: niveau BAC+2
Il est **tangent** à la trajectoire et pointe dans le sens du mouvement (dessin 1). Sa longueur $\|\vec{v}\|$ est la vitesse au sens courant, celle que la machine appelle l'**avance**.
:::

![1. Un point M(t) parcourt une ellipse x = 40 cos t, y = 20 sin t ; ses positions à t = 0 ; 0,5 ; 1 ; 1,5 ; 2 et 2,5, et à chaque fois la flèche vitesse, tangente à la courbe. 2. Les deux fonctions x(t) = 40 cos t et y(t) = 20 sin t tracées en fonction de t](img/courbes-trajectoire.svg)

**Ce que cela représente.**

- **Données.** À gauche, la trajectoire dans le plan ; à droite, ce que fait chaque coordonnée au cours du temps.
- **Méthode.** On remplace $t$ dans $M(t) = (40\cos t \,;\, 20\sin t)$ : en $t = 0$, $M = (40 \,; 0)$ ; en $t = \pi/2 \approx 1{,}57$, $M = (0 \,; 20)$.
- **Résultat.** $M(0) = (40 \,; 0)$, le bout droit de l'ellipse, et $M(\pi/2) = (0 \,; 20)$, en haut, un quart de tour plus tard.
- **Interprétation.** La courbe de gauche se lit en suivant les deux courbes de droite en même temps.

::: facile
On dérive chaque coordonnée.
On obtient le **vecteur vitesse**.
Cette flèche touche la courbe : elle est **tangente**.
Elle montre le sens du mouvement.
Sa longueur est la vitesse de l'outil.
:::

## La longueur : additionner des petits segments

<!-- zone-niveau longueur-segments : Terminale → BAC+2 -->
::: niveau Terminale
Pour mesurer la longueur d'une trajectoire, on la remplace par une ligne brisée de petits segments. Pendant une petite durée $h$, le point avance d'environ $x'(t)\,h$ en abscisse et $y'(t)\,h$ en ordonnée. D'après le théorème de Pythagore, le petit segment mesure environ :

$$\sqrt{x'(t)^2 + y'(t)^2}\; h$$

Additionner ces longueurs ressemble à additionner les aires de rectangles sous une courbe : on obtient une **intégrale**, celle de la norme de la vitesse. Sur l'arc de l'exercice 2, 4 segments donnent $\approx 4{,}66$ et l'intégrale vaut $14/3 \approx 4{,}67$.
:::

::: niveau BAC+1
Pour mesurer la longueur d'une trajectoire, on l'approche par une ligne brisée posée sur une subdivision $a = t_0 < t_1 < \dots < t_n = b$. Sur chaque petit intervalle, la dérivée de chaque coordonnée est presque constante, et le segment de $M(t_k)$ à $M(t_{k+1})$ mesure environ, par Pythagore :

$$\sqrt{x'(t_k)^2 + y'(t_k)^2}\;(t_{k+1} - t_k)$$

Leur somme est une somme de Riemann de la fonction $\|\vec{v}\|$ ; quand le pas tend vers 0, elle tend vers son intégrale. Sur l'arc de l'exercice 2, 4 segments donnent $\approx 4{,}66$ et la limite vaut $14/3 \approx 4{,}67$.
:::

::: niveau BAC+2
Pour mesurer la longueur d'une trajectoire, on la remplace par des segments. Sur un petit intervalle de temps $\mathrm{d}t$, le point avance de $\mathrm{d}x = x'(t)\,\mathrm{d}t$ et monte de $\mathrm{d}y = y'(t)\,\mathrm{d}t$. Le petit segment parcouru est l'hypoténuse d'un triangle rectangle (Pythagore) :

$$\mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \sqrt{x'(t)^2 + y'(t)^2}\;\mathrm{d}t$$

La longueur est la somme de tous ces petits segments : une intégrale.
:::

::: facile
On coupe la courbe en tout petits segments.
On calcule chaque segment avec Pythagore.
On additionne tous les segments.
On obtient la **longueur** de la courbe.
:::

## Les coordonnées polaires : distance et angle

<!-- zone-niveau polaires-distance-angle : Terminale → BAC+2 -->
::: niveau Terminale
Pour une came, un engrenage ou un perçage en couronne, on repère plutôt un point par sa **distance** $r$ au centre et son **angle** $\theta$ : ce sont les **coordonnées polaires**. En mathématiques expertes, ce sont le module et un argument du nombre complexe $z = x + \mathrm{i}y$, avec $z = r(\cos\theta + \mathrm{i}\sin\theta)$.

Pour la came du cours, $r = 20 + \frac{10}{\pi}\,\theta$ : en $\theta = \frac{\pi}{2}$, $r = 25$, donc le point est $(0 \,; 25)$, d'affixe $25\,\mathrm{i}$. Donner $r$ en fonction de $\theta$, c'est décrire la courbe par un angle qui avance.
:::

::: niveau BAC+1
Pour une came, un engrenage ou un perçage en couronne, on repère plutôt un point par sa **distance** $r$ au centre et son **angle** $\theta$ : ce sont les **coordonnées polaires**, celles de la base polaire de la cinématique. On écrit $\overrightarrow{OM} = r\,\vec{u}_r$, comme la forme trigonométrique $r\,\mathrm{e}^{\mathrm{i}\theta}$ d'un nombre complexe.

Une courbe polaire donne $r = r(\theta)$ : c'est la courbe paramétrée par l'angle $M(\theta) = \big(r(\theta)\cos\theta \,;\, r(\theta)\sin\theta\big)$. Pour la came du cours, $r(\pi/2) = 25$ et $M = (0 \,; 25)$.
:::

::: niveau BAC+2
Pour une came, un engrenage ou un perçage en couronne, il est plus naturel de repérer un point par sa **distance** $r$ au centre et son **angle** $\theta$. Ce sont les **coordonnées polaires**. Une courbe polaire donne la distance en fonction de l'angle, $r = r(\theta)$ : c'est une courbe paramétrée dont le paramètre est l'angle.
:::

::: facile
On repère un point par 2 nombres.
Le 1er nombre est la **distance** au centre.
Le 2e nombre est l'**angle**.
Ce sont les **coordonnées polaires**.
Elles servent pour les cames et les engrenages.
:::

## La courbure : à quel point la courbe tourne

<!-- zone-niveau courbure-cercle : Terminale → BAC+2 -->
::: niveau Terminale
Sur une droite, la direction ne change pas ; sur un petit cercle, elle change vite ; sur un grand cercle, lentement. En chaque point d'une courbe, on cherche le cercle qui l'**épouse** le mieux. Son rayon $R$ s'appelle, après le bac, le **rayon de courbure**.

En physique-chimie, un point qui tourne sur un cercle de rayon $R$ à la vitesse $v$ a une accélération vers le centre de $\frac{v^2}{R}$. On admet qu'elle donne aussi le cercle qui épouse l'ellipse : au bout, $v = 20$ et l'accélération vaut 40, donc $R = 400/40 = 10$ mm. Une fraise plus grosse n'y entre pas.
:::

::: niveau BAC+1
Sur une droite, la direction ne change pas ; sur un petit cercle, elle change vite ; sur un grand cercle, lentement. En chaque point d'une courbe, on cherche le cercle qui l'**épouse** le mieux, le **cercle osculateur**. Son rayon $R$ est le **rayon de courbure**, et la **courbure** est $\kappa = 1/R$.

En cinématique, un mouvement circulaire de rayon $R$ à la vitesse $v$ a une accélération normale $\frac{v^2}{R}$. Au bout de l'ellipse, $\vec{v} = (0 \,; 20)$ et $\vec{a} = (-40 \,; 0)$, perpendiculaire : $R = 400/40 = 10$ mm, comme dans l'exemple travaillé. Une fraise de rayon plus grand que $R$ n'entre pas dans ce creux.
:::

::: niveau BAC+2
Sur une droite, la direction ne change pas. Sur un petit cercle, elle change vite ; sur un grand cercle, lentement. En chaque point d'une courbe, on cherche le cercle qui l'**épouse** le mieux, le **cercle osculateur**. Son rayon $R$ est le **rayon de courbure**, et la **courbure** est $\kappa = 1/R$.

C'est la grandeur clé de la FAO : une fraise de rayon $r$ ne peut pas entrer dans un creux dont le rayon de courbure est plus petit que $r$. La courbure dit où la forme est **la plus serrée**.
:::

::: facile
Une courbe tourne plus ou moins fort.
En chaque point, on cherche le cercle qui suit le mieux la courbe.
Le rayon de ce cercle est le **rayon de courbure**.
Une fraise trop grosse entre mal dans un creux serré.
:::

## L'hélice : une courbe qui quitte le plan

Une courbe de l'espace peut, en plus de tourner, **sortir de son plan**. C'est le cas de l'hélice d'un filetage, d'un foret ou d'une interpolation hélicoïdale. La **torsion** mesure cette sortie : nulle pour une courbe plane, constante pour une hélice.

```mermaid
flowchart TB
    M["Point M(t)<br/>x(t), y(t)"] --> V["Vitesse<br/>x′, y′ : tangente"]
    V --> L["Longueur<br/>∫ √(x′² + y′²) dt"]
    V --> K["Courbure κ = 1/R<br/>rayon d'outil"]
    M --> P["Polaire<br/>r(θ) : cames"]
    M --> H["Espace<br/>hélice, torsion"]
```

> **À retenir** : une courbe paramétrée, c'est un point qui bouge. Ses dérivées donnent la **vitesse**, tangente ; la somme des petits segments donne la **longueur** ; le cercle qui l'épouse donne la **courbure**.

::: facile
Une **hélice** tourne et monte en même temps.
Par exemple, le filet d'une vis.
Elle sort du plan.
La **torsion** mesure cette sortie.
:::

# Les formules

## Vitesse et longueur d'arc

Pour $M(t) = (x(t) \,;\, y(t))$, $t$ allant de $a$ à $b$ :

$$\vec{v}(t) = \begin{pmatrix} x'(t) \\ y'(t) \end{pmatrix} \qquad \|\vec{v}(t)\| = \sqrt{x'(t)^2 + y'(t)^2}$$

$$L = \int_a^b \sqrt{x'(t)^2 + y'(t)^2}\;\mathrm{d}t$$

Pour le graphe d'une fonction, $y = f(x)$, on prend $x$ comme paramètre ($x' = 1$, $y' = f'(x)$) :

$$L = \int_a^b \sqrt{1 + f'(x)^2}\;\mathrm{d}x$$

**Ce que cela représente.**

- **Données.** La courbe est remplacée par une ligne brisée (dessin 1) ; le zoom (dessin 2) montre un seul petit segment.
- **Méthode.** Le segment avance de $\mathrm{d}x$, monte de $\mathrm{d}y$, et sa longueur est l'hypoténuse : $\mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2}$.
- **Résultat.** Avec 4 segments, $L \approx 4{,}66$, un peu moins que $14/3 \approx 4{,}67$ : un segment coupe toujours au plus court.
- **Interprétation.** L'intégrale additionne ces hypoténuses, comme l'intégrale du lycée additionnait des rectangles.

![1. L'arc x = t², y = (2/3)t³ pour t de 0 à √3, et une ligne brisée de 4 segments qui l'approche : ≈ 4,66 au lieu de 14/3 ≈ 4,67. 2. Zoom sur un petit morceau : le segment ds est l'hypoténuse du triangle de côtés dx = x′(t) dt et dy = y′(t) dt](img/courbes-longueur.svg)

Il y a une deuxième lecture, très utile : $\|\vec{v}(t)\|$ est une vitesse, et la distance parcourue est l'**aire sous la courbe de la vitesse**, exactement comme en physique. L'exercice 2 le montre sur un graphe.

## Coordonnées polaires

Un point à la distance $r$ du centre, dans la direction $\theta$, a pour coordonnées :

$$x = r\cos\theta \qquad y = r\sin\theta$$

Dans l'autre sens :

$$r = \sqrt{x^2 + y^2} \qquad \tan\theta = \frac{y}{x}$$

Pour une courbe polaire $r(\theta)$, le petit segment s'écrit $\mathrm{d}s = \sqrt{r^2 + r'^2}\;\mathrm{d}\theta$ : le terme $r\,\mathrm{d}\theta$ est l'arc parcouru en tournant, le terme $r'\,\mathrm{d}\theta$ celui parcouru en s'éloignant du centre.

**Ce que cela représente.**

- **Données.** À gauche, le point M à la distance $r$ du centre, dans la direction $\theta$. À droite, une came en **spirale d'Archimède**, $r = 20 + \frac{10}{\pi}\,\theta$.
- **Méthode.** Ses coordonnées sont les projections $x = r\cos\theta$ et $y = r\sin\theta$ ; pour la came, on remplace $\theta$ par $0$, $\pi/2$ et $\pi$.
- **Résultat.** $r = 20$, puis $r = 25$, puis $r = 30$.
- **Interprétation.** Le rayon grandit régulièrement avec l'angle : le poussoir monte de 10 mm à vitesse constante pendant un demi-tour, puis retombe.

![1. Le point M repéré par sa distance r et son angle θ, avec ses projections r cos θ et r sin θ. 2. Une came en spirale r = 20 + 10θ/π : r = 20 en θ = 0, 25 en θ = π/2, 30 en θ = π, puis un arc de cercle de rayon 20](img/courbes-polaire.svg)

## Courbure et rayon de courbure

Pour une courbe paramétrée :

$$\kappa = \frac{|x'\,y'' - y'\,x''|}{\left(x'^2 + y'^2\right)^{3/2}} \qquad R = \frac{1}{\kappa}$$

Pour le graphe d'une fonction $y = f(x)$ :

$$\kappa = \frac{|f''(x)|}{\left(1 + f'(x)^2\right)^{3/2}}$$

Le numérateur mesure à quel point la direction change (il fait intervenir les dérivées secondes, l'accélération) ; le dénominateur ramène ce changement à la distance parcourue, pour que le résultat ne dépende pas de la vitesse à laquelle on parcourt la courbe.

**Ce que cela représente.**

- **Données.** En trois points de l'ellipse, on a tracé le cercle qui l'épouse.
- **Méthode.** On lit son rayon, $R = 1/\kappa$, calculé dans l'exemple travaillé.
- **Résultat.** Au bout de l'ellipse, $R = 10$ mm ; au milieu du grand côté, $R = 80$ mm ; entre les deux, $R \approx 39{,}5$ mm.
- **Interprétation.** Là où la courbe tourne fort, le cercle est petit. Son centre est toujours du côté intérieur du virage.

![Une ellipse et trois cercles osculateurs : petit au bout de l'ellipse (R = 10), grand au milieu du grand côté (R = 80), moyen entre les deux (R ≈ 39,5)](img/courbes-courbure.svg)

## Courbes de l'espace : courbure et torsion

Pour $M(t) = (x(t) \,;\, y(t) \,;\, z(t))$, on note $\vec{v} = M'$ et $\vec{a} = M''$. Avec le produit vectoriel $\wedge$ du cours sur les [torseurs](torseurs-statique.md) :

$$\kappa = \frac{\|\vec{v} \wedge \vec{a}\|}{\|\vec{v}\|^3}$$

$$\tau = \frac{(\vec{v} \wedge \vec{a}) \cdot M'''}{\|\vec{v} \wedge \vec{a}\|^2}$$

Pour l'**hélice** de rayon $a$ qui monte de $c$ par radian, $M(t) = (a\cos t \,;\, a\sin t \,;\, c\,t)$, le calcul donne des valeurs constantes :

$$\kappa = \frac{a}{a^2 + c^2} \qquad \tau = \frac{c}{a^2 + c^2}$$

Le **pas** est la montée sur un tour : $p = 2\pi c$.

**Ce que cela représente.**

- **Données.** L'hélice est enroulée sur un cylindre de rayon $a$ ; on déroule le cylindre (dessin 2 de l'exercice 6).
- **Méthode.** Un tour devient l'hypoténuse d'un triangle rectangle de base $2\pi a$ et de hauteur le pas $p = 2\pi c$.
- **Résultat.** La pente $p / (2\pi a)$ est constante, donc la torsion aussi ; si $c = 0$, $\kappa = 1/a$ et $\tau = 0$.
- **Interprétation.** L'hélice monte toujours au même rythme ; sans montée, elle redevient un cercle.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $M(t)$ | position à l'instant $t$ | point piloté d'une trajectoire d'outil |
| $\vec{v}(t)$ | vitesse, tangente | avance de la machine |
| $L$ | longueur d'arc | longueur de trajectoire, temps d'usinage |
| $r(\theta)$ | courbe polaire | profil de came |
| $R = 1/\kappa$ | rayon de courbure | plus grand rayon d'outil ou de galet |
| $\tau$ | torsion | hélice de filetage, interpolation hélicoïdale |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    R["Repères et vecteurs<br/>(fil 2)"] --> C["Courbes<br/>paramétrées (F411)"]
    D["Dérivées<br/>(F111)"] --> C
    I["Intégrales<br/>(F211)"] --> C
    C --> A["CAO<br/>profils, raccordements"]
    C --> F["FAO<br/>trajectoires d'outil"]
    C --> M["Cames<br/>et engrenages"]
```

Les [repères et vecteurs](reperes-vecteurs.md) donnaient la position d'un point ; ici, le point bouge, et sa position devient une fonction du temps. La dérivée des [dérivées et différentielles](../fil-1-linearite/derivees-differentielles.md) donne la vitesse, tangente à la trajectoire ; l'intégrale du [calcul intégral](../fil-1-linearite/calcul-integral.md) donne la longueur. Le cosinus et le sinus du fil 3 fabriquent les cercles, les ellipses et les hélices.

En atelier, ce cours est le langage des logiciels de **CAO** et de **FAO** : une trajectoire d'outil est une courbe paramétrée, l'avance est la norme de la vitesse, le temps d'usinage est la longueur divisée par l'avance, et le rayon de courbure minimal d'un profil fixe le plus gros outil utilisable.

# Exemple travaillé

**Quelle fraise pour une poche elliptique ?** Une poche elliptique de 80 × 40 mm doit être usinée. Son contour s'écrit $x = 40\cos t$, $y = 20\sin t$, pour $t$ de 0 à $2\pi$. On cherche le plus gros rayon de fraise qui permet d'atteindre tout le contour, puis la longueur du contour.

**Étape 1, dériver deux fois.** Chaque coordonnée se dérive séparément :

$$x' = -40\sin t \qquad y' = 20\cos t$$

$$x'' = -40\cos t \qquad y'' = -20\sin t$$

**Étape 2, le numérateur de la courbure.** On calcule $x'\,y'' - y'\,x''$ :

$$(-40\sin t)(-20\sin t) - (20\cos t)(-40\cos t) = 800\sin^2 t + 800\cos^2 t = 800$$

Il ne dépend pas de $t$, grâce à $\cos^2 t + \sin^2 t = 1$.

**Étape 3, le rayon de courbure.** Le carré de la vitesse vaut $x'^2 + y'^2 = 1\,600\sin^2 t + 400\cos^2 t$, donc

$$R(t) = \frac{\left(1\,600\sin^2 t + 400\cos^2 t\right)^{3/2}}{800}$$

Aux deux bouts ($t = 0$ et $t = \pi$), $\sin t = 0$ et $\cos^2 t = 1$ :

$$R = \frac{400^{3/2}}{800} = \frac{8\,000}{800} = 10 \text{ mm}$$

Au milieu des grands côtés ($t = \frac{\pi}{2}$ et $\frac{3\pi}{2}$), $\sin^2 t = 1$ et $\cos t = 0$ :

$$R = \frac{1\,600^{3/2}}{800} = \frac{64\,000}{800} = 80 \text{ mm}$$

Entre les deux, en $t = \frac{\pi}{4}$, $\sin^2 t = \cos^2 t = \frac{1}{2}$ :

$$R = \frac{(800 + 200)^{3/2}}{800} = \frac{1\,000^{3/2}}{800} \approx \frac{31\,623}{800} \approx 39{,}5 \text{ mm}$$

**Étape 4, conclure pour la fraise.** Le plus petit rayon de courbure vaut 10 mm, aux deux bouts. Une fraise de rayon 10 mm (diamètre 20) y touche juste le contour ; une fraise plus grosse laisserait de la matière dans les bouts.

On choisit en pratique un diamètre un peu plus petit, par exemple 16 mm, pour ne pas usiner au rayon limite.

![1. La poche elliptique 80 × 40 mm avec une fraise de rayon 10 mm au bout et le cercle osculateur de rayon 80 au milieu du grand côté. 2. Le rayon de courbure R(t) de 0 à 2π : minimum 10 en t = 0, π et 2π, maximum 80 en t = π/2 et 3π/2, ≈ 39,5 en t = π/4](img/courbes-ex.svg)

**Sur le graphe.**

- **Fraise.** À gauche, la fraise de rayon 10 mm, au bout de la poche, se confond avec l'ellipse sur une petite longueur : c'est le cercle osculateur.
- **Grand cercle.** En pointillés, de rayon 80, il épouse le milieu du grand côté, presque droit.
- **Courbe $R(t)$.** À droite, elle descend à 10 aux bouts ($t = 0$, $\pi$, $2\pi$), monte à 80 au milieu des grands côtés et passe par $\approx 39{,}5$ en $t = \pi/4$.
- **Interprétation.** Le plus gros rayon de fraise se lit au **minimum** de cette courbe, la ligne orange.

**Étape 5, la longueur du contour.** La formule donne

$$L = \int_0^{2\pi} \sqrt{1\,600\sin^2 t + 400\cos^2 t}\;\mathrm{d}t$$

Cette intégrale n'a pas de primitive simple : c'est un cas courant, et on la calcule **numériquement**, en additionnant des petits segments (fil 5).

```python run
from math import cos, sin, pi, hypot

SEMI_MAJOR_AXIS = 40  # mm
SEMI_MINOR_AXIS = 20  # mm


def ellipse_point(t):
    """Point of the pocket contour at parameter t."""
    return SEMI_MAJOR_AXIS * cos(t), SEMI_MINOR_AXIS * sin(t)


def polyline_length(segment_count):
    """Sum of the lengths of segment_count chords laid on the ellipse."""
    total = 0.0
    for k in range(segment_count):
        x_start, y_start = ellipse_point(2 * pi * k / segment_count)
        x_end, y_end = ellipse_point(2 * pi * (k + 1) / segment_count)
        total += hypot(x_end - x_start, y_end - y_start)
    return total


for segment_count in (8, 100, 10000):
    length = polyline_length(segment_count)
    print(f"{segment_count:>6} segments : L ≈ {length:.2f} mm")
```

Avec 8 segments, on trouve $\approx 189{,}00$ mm ; avec 10 000, $\approx 193{,}77$ mm. Le contour mesure environ **193,8 mm**. À une avance de 600 mm/min, un tour de contour prend $193{,}8 / 600 \approx 0{,}32$ min, soit environ 19 s.

# Pièges classiques

> **Piège classique** : prendre le paramètre $t$ pour l'angle polaire. Sur l'ellipse $x = 40\cos t$, $y = 20\sin t$, le point de paramètre $t = \frac{\pi}{4}$ est $(20\sqrt{2} \,; 10\sqrt{2}) \approx (28{,}3 \,; 14{,}1)$, dont l'angle vu du centre vaut
>
> $$\arctan\frac{20\sin(\pi/4)}{40\cos(\pi/4)} = \arctan\frac{1}{2} \approx 26{,}6°$$
>
> pas 45°. Sur un cercle les deux coïncident ; sur une ellipse, non.

> **Piège n°2** : additionner les vitesses au lieu de les combiner. La longueur se calcule avec $\sqrt{x'^2 + y'^2}$, jamais avec $|x'| + |y'|$ : on additionne les petits déplacements comme les côtés d'un triangle rectangle (Pythagore), pas comme des nombres.

> **Piège n°3** : confondre courbure et rayon. Une **grande** courbure correspond à un **petit** rayon, là où la forme est la plus serrée. Pour choisir un outil, on cherche le **minimum** du rayon de courbure, donc le **maximum** de la courbure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un arc de contournage

**Difficulté : 1/5**

Une fraise contourne un arc de cercle de rayon 20 mm. Son centre suit $x = 20\cos t$, $y = 20\sin t$, pour $t$ de 0 à $\pi$.

1. Donner les points de départ et d'arrivée, et le point de paramètre $t = \pi/2$.
2. Calculer le vecteur vitesse en $t = \pi/2$ et sa norme.
3. Calculer la longueur de l'arc.

**Solution**

1. **Points.** Départ $(20 \,; 0)$, arrivée $(-20 \,; 0)$ ; en $t = \pi/2$, le point est $(0 \,; 20)$, au sommet de l'arc.
2. **Vitesse.** $\vec{v}(t) = (-20\sin t \,; 20\cos t)$, donc $\vec{v}(\pi/2) = (-20 \,; 0)$, de norme 20 : elle est horizontale, tangente à l'arc au sommet.
3. **Longueur.** La norme de la vitesse vaut 20 pour tout $t$ : $L = 20 \times \pi \approx 62{,}83$ mm.

::: demonstration

**Données.** $x = 20\cos t$, $y = 20\sin t$, $t \in [0 \,; \pi]$.

**On cherche.** Les points remarquables, la vitesse en $t = \pi/2$ et la longueur.

**Raisonnement.** Démonstration directe : on dérive chaque coordonnée, puis on intègre la norme de la vitesse.

**Étape 1.** On dérive : $x'(t) = -20\sin t$ et $y'(t) = 20\cos t$.

**Étape 2.** La norme vaut $\sqrt{400\sin^2 t + 400\cos^2 t} = \sqrt{400} = 20$, car $\sin^2 t + \cos^2 t = 1$.

**Étape 3.** On intègre une constante :

$$L = \int_0^{\pi} 20\;\mathrm{d}t = 20\pi \approx 62{,}83$$

**Conclusion.** La fraise va de $(20 \,; 0)$ à $(-20 \,; 0)$ en parcourant 62,83 mm, la moitié du périmètre d'un cercle de rayon 20 mm.

:::

```python run
from math import cos, pi, sin, sqrt

RADIUS = 20   # mm
STEP_COUNT = 1000

t = pi / 2
velocity = (-RADIUS * sin(t), RADIUS * cos(t))
print(f"v(π/2) = ({velocity[0]:g} ; {round(velocity[1], 9) + 0.0:g})")
step = pi / STEP_COUNT
length = sum(sqrt((RADIUS * sin((k + 0.5) * step))**2 + (RADIUS * cos((k + 0.5) * step))**2) * step
             for k in range(STEP_COUNT))
print(f"L = {length:.2f} mm ; 20π = {RADIUS * pi:.2f} mm".replace(".", ","))
```

![Exercice 1 : arc de contournage x = 20 cos t, y = 20 sin t (mm), pour t de 0 à π ; départ (20 ; 0), arrivée (−20 ; 0) ; en t = π/2 le point est en (0 ; 20) et la vitesse vaut (−20 ; 0), tangente à l'arc ; longueur de l'arc 20π ≈ 62,83 mm](img/courbes-arc.svg)

**Sur le graphe.**

- **Arc.** Le demi-cercle bleu va du point vert au point violet, dans le sens inverse des aiguilles d'une montre.
- **Vitesse.** Au sommet, la flèche rouge est horizontale et pointe vers la gauche : elle est tangente à l'arc.
- **Interprétation.** La vitesse garde la même norme tout le long : la longueur est simplement 20 fois l'angle balayé, $\pi$.

## Exercice 2 — Longueur d'un arc

**Difficulté : 2/5**

On considère la courbe $x = t^2$, $y = \frac{2}{3}t^3$, pour $t$ de 0 à $\sqrt{3}$.

1. Donner les points de départ et d'arrivée, et le vecteur vitesse en $t = 1$.
2. Calculer la longueur de l'arc.

**Solution**

1. **Points et vitesse.** En $t = 0$, le point est $(0 \,; 0)$. En $t = \sqrt{3}$ :

   $$x = (\sqrt{3})^2 = 3 \qquad y = \frac{2}{3}(\sqrt{3})^3 = \frac{2}{3} \times 3\sqrt{3} = 2\sqrt{3} \approx 3{,}46$$

   Les dérivées sont $x' = 2t$ et $y' = 2t^2$. En $t = 1$, le vecteur vitesse vaut $(2 \,; 2)$ : il pointe à 45°, et sa norme vaut $\sqrt{4 + 4} = 2\sqrt{2}$.

2. **Longueur.** La norme de la vitesse se simplifie, car $t \ge 0$ :

   $$\|\vec{v}\| = \sqrt{4t^2 + 4t^4} = \sqrt{4t^2(1 + t^2)} = 2t\sqrt{1 + t^2}$$

   On pose $u = 1 + t^2$, donc $\mathrm{d}u = 2t\,\mathrm{d}t$ ; $u$ va de 1 à 4 :

   $$L = \int_0^{\sqrt{3}} 2t\sqrt{1 + t^2}\;\mathrm{d}t = \int_1^4 \sqrt{u}\;\mathrm{d}u = \left[\frac{2}{3}u^{3/2}\right]_1^4$$

   $$L = \frac{2}{3}(8 - 1) = \frac{14}{3} \approx 4{,}67$$

   Contrôle de bon sens : la corde, en ligne droite de $(0 \,; 0)$ à $(3 \,; 2\sqrt{3})$, mesure $\sqrt{9 + 12} = \sqrt{21} \approx 4{,}58$. L'arc est un peu plus long, ce qui est logique : la ligne droite est le plus court chemin.

::: demonstration

**Données.** $x = t^2$, $y = \frac{2}{3}t^3$, $t \in [0 \,; \sqrt{3}]$.

**Raisonnement.** Démonstration directe : la norme de la vitesse, puis un changement de variable dans l'intégrale de longueur.

On dérive chaque coordonnée :

$$x'(t) = 2t \qquad y'(t) = 2t^2$$

On écrit la norme de la vitesse :

$$\|\vec{v}\| = \sqrt{4t^2 + 4t^4}$$

On met $4t^2$ en facteur sous la racine ; comme $t \ge 0$, $\sqrt{4t^2} = 2t$ :

$$\|\vec{v}\| = 2t\sqrt{1 + t^2}$$

On pose $u = 1 + t^2$, donc $\mathrm{d}u = 2t\,\mathrm{d}t$ ; $u$ va de 1 à 4 :

$$L = \int_0^{\sqrt{3}} 2t\sqrt{1 + t^2}\;\mathrm{d}t = \int_1^4 \sqrt{u}\;\mathrm{d}u$$

Une primitive de $\sqrt{u}$ est $\frac{2}{3}u^{3/2}$ :

$$L = \frac{2}{3}\left(4^{3/2} - 1^{3/2}\right) = \frac{2}{3}(8 - 1) = \frac{14}{3}$$

**Conclusion.** L'arc va de $(0 \,; 0)$ à $(3 \,; 2\sqrt{3})$, la vitesse en $t = 1$ est $(2 \,; 2)$, et la longueur vaut $14/3 \approx 4{,}67$.

:::

```python run
from math import sqrt

STEP_COUNT = 100000
START, END = 0, sqrt(3)


def speed(t):
    """Norm of the velocity: 2t sqrt(1 + t^2)."""
    return 2 * t * sqrt(1 + t * t)


step = (END - START) / STEP_COUNT
length = 0.0
for k in range(STEP_COUNT):
    midpoint = START + (k + 0.5) * step
    length += speed(midpoint) * step
print(f"L ≈ {length:.4f} ; 14/3 = {14 / 3:.4f}")
```

![1. L'arc de (0 ; 0) à (3 ; 2√3), le point de paramètre t = 1 en (1 ; 2/3) et sa vitesse (2 ; 2). 2. La courbe de la vitesse v(t) = 2t √(1 + t²) : elle vaut 2√2 en t = 1 et 4√3 en t = √3 ; l'aire dessous, de 0 à √3, vaut 14/3](img/courbes-ex1.svg)

**Sur le graphe.**

- **Arc.** À gauche, l'arc exact, avec la flèche vitesse $(2 \,; 2)$ en $t = 1$, tangente à la courbe.
- **Vitesse.** À droite, $v(t) = 2t\sqrt{1 + t^2}$ vaut $2\sqrt{2} \approx 2{,}83$ en $t = 1$ et $4\sqrt{3} \approx 6{,}93$ en $t = \sqrt{3}$.
- **Aire orange.** Sous cette courbe, de 0 à $\sqrt{3}$, elle vaut exactement $\frac{14}{3}$.
- **Interprétation.** La longueur de l'arc est la distance parcourue : l'aire sous la vitesse.

## Exercice 3 — Rayon de courbure d'un profil de came

**Difficulté : 3/5**

Le fond d'une came à rainure a pour profil $y = \frac{x^2}{40}$ (mm), pour $x$ de $-30$ à $30$. Un galet roule au fond de la rainure.

1. Calculer le rayon de courbure en $x = 0$, en $x = 20$ et en $x = 30$.
2. Quel est le plus grand rayon de galet qui touche le fond de la rainure ? Un galet de rayon 15 mm convient-il ?

**Solution**

1. **Rayon de courbure.** Les dérivées sont $f'(x) = \frac{x}{20}$ et $f''(x) = \frac{1}{20}$. Le rayon de courbure est l'inverse de la courbure :

   $$R(x) = \frac{\left(1 + \frac{x^2}{400}\right)^{3/2}}{1/20} = 20\left(1 + \frac{x^2}{400}\right)^{3/2}$$

   En $x = 0$ : $R = 20$ mm.

   En $x = 20$ :

   $$1 + \frac{400}{400} = 2$$

   et $2^{3/2} = 2\sqrt{2} \approx 2{,}83$, donc $R \approx 56{,}6$ mm.

   En $x = 30$ :

   $$1 + \frac{900}{400} = 3{,}25$$

   et $3{,}25^{3/2} \approx 5{,}86$, donc $R \approx 117$ mm.

2. **Galet.** Le profil est le plus serré au fond, en $x = 0$, avec $R = 20$ mm : c'est le minimum de $R(x)$, car $1 + \frac{x^2}{400}$ est le plus petit en $x = 0$.

   Un galet de rayon 20 mm épouse juste le fond ; plus gros, il resterait coincé sur les flancs sans toucher le fond. Un galet de rayon **15 mm** convient : il touche le fond en un seul point et laisse une marge de 5 mm.

::: demonstration

**Données.** $f(x) = \frac{x^2}{40}$ (mm), $x \in [-30 \,; 30]$ ; galet de rayon 15 mm.

**Raisonnement.** Démonstration directe : la formule du rayon de courbure d'un graphe, puis son minimum comparé au rayon du galet.

On dérive deux fois :

$$f'(x) = \frac{x}{20} \qquad f''(x) = \frac{1}{20}$$

Le rayon de courbure est l'inverse de la courbure du graphe :

$$R(x) = \frac{\left(1 + f'(x)^2\right)^{3/2}}{\lvert f''(x) \rvert} = 20\left(1 + \frac{x^2}{400}\right)^{3/2}$$

On remplace $x$ par 0, 20 et 30 :

$$R(0) = 20 \qquad R(20) = 20 \times 2^{3/2} \approx 56{,}6 \qquad R(30) = 20 \times 3{,}25^{3/2} \approx 117$$

La parenthèse $1 + \frac{x^2}{400}$ est la plus petite en $x = 0$, donc le minimum de $R$ est :

$$R_{\min} = R(0) = 20$$

Le galet touche le fond si son rayon est au plus ce minimum :

$$15 \le 20$$

**Conclusion.** $R = 20$ mm au fond, $R \approx 56{,}6$ mm en $x = 20$, $R \approx 117$ mm en $x = 30$ ; un galet de rayon 15 mm convient.

:::

```python run
BOTTOM_RADIUS = 20  # mm, equal to 1 / f''(x)
ROLLER_RADIUS = 15  # mm


def curvature_radius(x):
    """Radius of curvature of y = x^2 / 40 at abscissa x (mm)."""
    return BOTTOM_RADIUS * (1 + x**2 / 400) ** 1.5


for x in (0, 20, 30):
    print(f"R({x}) = {curvature_radius(x):.1f} mm")

smallest_radius = min(curvature_radius(tenth / 10) for tenth in range(-300, 301))
verdict = "convient" if ROLLER_RADIUS <= smallest_radius else "trop gros"
print(f"galet de {ROLLER_RADIUS} mm :", verdict)
```

![1. Le profil y = x²/40, le cercle osculateur de rayon 20 au fond, celui de rayon ≈ 56,6 en x = 20, et un galet de rayon 15 posé au fond. 2. La courbe R(x) = 20 (1 + x²/400)^(3/2) : minimum 20 en x = 0, ≈ 56,6 en x = ±20, ≈ 117 en x = 30, et la ligne du galet à 15](img/courbes-ex2.svg)

**Sur le graphe.**

- **Cercles.** À gauche, le cercle orange de rayon 20, centré en $(0 \,; 20)$, épouse le fond ; le violet, de rayon $\approx 56{,}6$, épouse la courbe en $x = 20$.
- **Galet.** Le galet vert de rayon 15 tient dans le fond.
- **Courbe $R(x)$.** À droite, symétrique, elle est la plus basse en $x = 0$ (20 mm) et monte vite sur les côtés.
- **Interprétation.** Le galet convient tant que son rayon reste sous le minimum de cette courbe : la ligne verte, à 15, est bien en dessous.

## Exercice 4 — Une came en spirale

**Difficulté : 3/5**

Une came de levée a pour profil, en coordonnées polaires, $r(\theta) = 20 + \dfrac{5}{\pi}\,\theta$ (mm), pour $\theta$ de 0 à $2\pi$. Un poussoir en appui sur le profil monte quand la came tourne.

1. Calculer $r$ pour $\theta = 0$, $\pi/2$, $\pi$, $3\pi/2$ et $2\pi$, puis les coordonnées cartésiennes de ces points.
2. Quelle est la levée sur un tour ? Quelle levée par degré de rotation ?
3. Écrire les équations paramétriques $x(\theta)$, $y(\theta)$ du profil.

**Solution**

1. **Points.** $r = 20$ ; 22,5 ; 25 ; 27,5 ; 30 mm. Avec $x = r\cos\theta$ et $y = r\sin\theta$ : $(20 \,; 0)$, $(0 \,; 22{,}5)$, $(-25 \,; 0)$, $(0 \,; -27{,}5)$ et $(30 \,; 0)$.
2. **Levée.** De 20 à 30 mm : 10 mm par tour, soit $10 / 360 \approx 0{,}0278$ mm par degré, la même partout : c'est la propriété de la spirale d'Archimède.
3. **Équations.** $x(\theta) = \left(20 + \tfrac{5}{\pi}\theta\right)\cos\theta$ et $y(\theta) = \left(20 + \tfrac{5}{\pi}\theta\right)\sin\theta$.

::: demonstration

**Données.** $r(\theta) = 20 + \dfrac{5}{\pi}\,\theta$, pour $\theta \in [0 \,; 2\pi]$.

**On cherche.** Les points remarquables, la levée, puis les équations cartésiennes paramétrées.

**Raisonnement.** Démonstration directe : on remplace $\theta$, puis on applique le passage des coordonnées polaires aux coordonnées cartésiennes.

**Étape 1.** Pour $\theta = \pi/2$ : $r = 20 + 5 \times 0{,}5 = 22{,}5$, puis $x = 22{,}5\cos(\pi/2) = 0$ et $y = 22{,}5\sin(\pi/2) = 22{,}5$. Les autres points se calculent de même.

**Étape 2.** $r$ est une fonction affine de $\theta$, de coefficient $5/\pi$ mm par radian. Sur un tour, $\theta$ augmente de $2\pi$ :

$$\Delta r = \frac{5}{\pi} \times 2\pi = 10$$

Un degré vaut $\pi/180$ radian, d'où une levée de $10 / 360 \approx 0{,}0278$ mm par degré.

**Étape 3.** Les relations $x = r\cos\theta$ et $y = r\sin\theta$ donnent les équations paramétriques, avec $\theta$ comme paramètre.

**Conclusion.** Le profil passe de 20 à 30 mm du centre en un tour, avec une levée régulière d'environ 0,0278 mm par degré.

:::

```python run
from math import cos, pi, sin

BASE_RADIUS = 20       # mm
LIFT_PER_RADIAN = 5 / pi


def radius(theta):
    """Polar radius of the cam profile."""
    return BASE_RADIUS + LIFT_PER_RADIAN * theta


def fr(value):
    """Number with a French decimal comma, -0 shown as 0."""
    return f"{round(value, 6) + 0.0:g}".replace(".", ",")


for k, name in enumerate(("0", "π/2", "π", "3π/2", "2π")):
    theta = k * pi / 2
    r = radius(theta)
    print(f"θ = {name} : r = {fr(r)} ; point ({fr(r * cos(theta))} ; {fr(r * sin(theta))})")
lift = radius(2 * pi) - radius(0)
print(f"levée : {fr(lift)} mm par tour, {lift / 360:.4f} mm par degré".replace(".", ","))
```

![Exercice 4 : came en spirale d'Archimède r = 20 + (5/π) θ (mm), pour θ de 0 à 2π ; points (20 ; 0) à θ = 0, (0 ; 22,5) à π/2, (−25 ; 0) à π, (0 ; −27,5) à 3π/2, (30 ; 0) à 2π : la levée vaut 10 mm par tour, soit environ 0,0278 mm par degré](img/courbes-spirale.svg)

**Sur le graphe.**

- **Spirale.** Le profil bleu s'éloigne du centre régulièrement en tournant dans le sens direct.
- **Fermeture.** Au bout d'un tour, il revient sur l'axe des $x$ 10 mm plus loin : le trait rouge est la levée totale.
- **Interprétation.** Le saut final de 30 à 20 mm est la chute du poussoir, qu'il faut raccorder par un profil de retour.

## Exercice 5 — Graver une ondulation

**Difficulté : 4/5**

Une machine de gravure suit le profil $y = 2\sin(x/5)$ (mm), pour $x$ de 0 à $10\pi$, soit une période. On l'écrit comme courbe paramétrée $x = t$, $y = 2\sin(t/5)$. La pointe avance à 300 mm/min, et la fraise conique laisse un sillon de rayon 3 mm.

1. Calculer le rayon de courbure aux sommets de l'ondulation.
2. Le sillon de rayon 3 mm peut-il suivre les virages sans déformer le motif ?
3. Calculer la longueur de la trajectoire par une méthode numérique, et la durée de gravure.

**Solution**

1. **Courbure.** $y' = 0{,}4\cos(t/5)$ et $y'' = -0{,}08\sin(t/5)$. Aux sommets, $y' = 0$ et $\lvert y'' \rvert = 0{,}08$, donc $R = 1 / 0{,}08 = 12{,}5$ mm.
2. **Sillon.** Le plus petit rayon de courbure, 12,5 mm, dépasse largement les 3 mm du sillon : le motif est respecté.
3. **Longueur.** $L = \int_0^{10\pi} \sqrt{1 + 0{,}16\cos^2(t/5)}\;\mathrm{d}t \approx 32{,}64$ mm, contre 31,42 mm en ligne droite. À 300 mm/min, soit 5 mm/s, la gravure dure environ 6,53 s.

::: demonstration

**Données.** $x = t$, $y = 2\sin(t/5)$, $t \in [0 \,; 10\pi]$ ; avance 300 mm/min ; sillon de rayon 3 mm.

**On cherche.** Le rayon de courbure minimal, puis la longueur et la durée.

**Raisonnement.** Démonstration directe : formule de la courbure d'une courbe paramétrée, étude des maxima de $\lvert y'' \rvert$, puis intégrale de longueur calculée numériquement.

**Étape 1.** Avec $x' = 1$ et $x'' = 0$, la courbure s'écrit :

$$\kappa = \frac{\lvert y'' \rvert}{(1 + y'^2)^{3/2}}$$

**Étape 2.**

:::: calcul Courbure maximale
- [3] On dérive : $y' = \dfrac{2}{5}\cos(t/5) = 0{,}4\cos(t/5)$ et $y'' = -0{,}08\sin(t/5)$.
- [4] Le numérateur $\lvert y'' \rvert$ est maximal, égal à 0,08, quand $\sin(t/5) = \pm 1$ ; au même instant $\cos(t/5) = 0$, donc le dénominateur vaut 1, sa plus petite valeur.
- [1] La courbure maximale et le rayon minimal valent donc :

  $$\kappa_{\max} = 0{,}08 \qquad R_{\min} = \frac{1}{0{,}08} = 12{,}5$$

::::

**Étape 3.** La norme de la vitesse vaut $\sqrt{1 + 0{,}16\cos^2(t/5)}$ : elle n'a pas de primitive simple. La méthode des rectangles au point milieu, avec 100 000 pas, donne $L \approx 32{,}64$. La durée vaut $32{,}64 / 5 \approx 6{,}53$ s.

**Conclusion.** Le rayon de courbure ne descend pas sous 12,5 mm, ce qui convient au sillon de 3 mm ; la trajectoire mesure environ 32,64 mm et se grave en 6,53 s environ.

:::

```python run
from math import cos, pi, sin, sqrt

AMPLITUDE = 2         # mm
WAVE = 5              # mm, x/5 in the sine
FEED = 300 / 60       # mm/s
GROOVE_RADIUS = 3     # mm
STEP_COUNT = 100000

end = 2 * pi * WAVE
step = end / STEP_COUNT
length = 0.0
min_radius = float("inf")
for k in range(STEP_COUNT):
    t = (k + 0.5) * step
    slope = AMPLITUDE / WAVE * cos(t / WAVE)
    bend = -AMPLITUDE / WAVE**2 * sin(t / WAVE)
    length += sqrt(1 + slope**2) * step
    if bend != 0:
        min_radius = min(min_radius, (1 + slope**2) ** 1.5 / abs(bend))
print(f"rayon de courbure minimal ≈ {min_radius:.2f} mm".replace(".", ","))
print("sillon :", "convient" if GROOVE_RADIUS < min_radius else "trop gros")
print(f"L ≈ {length:.2f} mm ; durée ≈ {length / FEED:.2f} s".replace(".", ","))
```

![Exercice 5 : gravure ondulée y = 2 sin(x/5) (mm) sur une période, x de 0 à 10π ≈ 31,42 mm ; aux sommets (5π/2 ; 2) et (15π/2 ; −2), rayon de courbure minimal 12,5 mm (cercles verts) ; longueur de la trajectoire ≈ 32,64 mm, gravée en ≈ 6,53 s à 300 mm/min](img/courbes-gravure.svg)

**Sur le graphe.**

- **Cercles osculateurs.** Aux sommets, les arcs verts de rayon 12,5 mm épousent l'ondulation.
- **Échelle.** Les deux axes ont la même échelle : l'ondulation est vraiment douce.
- **Interprétation.** Un sillon de 3 mm, quatre fois plus petit que le rayon de courbure, suit le motif sans l'écraser.

## Exercice 6 — Interpolation hélicoïdale

**Difficulté : 4/5**

**Énoncé.** Pour fileter un alésage à la fraise, la commande numérique fait suivre au centre de l'outil une **hélice** : un cercle de rayon 10 mm autour de l'axe de l'alésage, en montant de 2 mm (le pas du filetage) à chaque tour. On fait 3 tours, avec une avance de 400 mm/min.

![1. Le centre de la fraise suit une hélice de rayon 10 mm et de pas 2 mm autour de l'axe z, sur 3 tours, à partir du point de départ. 2. Un tour déroulé à plat : un triangle rectangle de base ≈ 62,83 mm et de hauteur 2 mm, d'hypoténuse ≈ 62,86 mm, avec l'angle d'hélice α ≈ 1,82°](img/courbes-helice.svg)

1. Écrire les équations paramétriques de l'hélice.
2. Calculer la longueur d'un tour, puis de la trajectoire, et la durée de l'usinage.
3. Calculer la courbure, le rayon de courbure et la torsion. Que signifient ces valeurs ?
4. Calculer l'angle d'hélice.

**Solution**

1. **Équations.** Le cercle de rayon 10 s'écrit $x = 10\cos t$, $y = 10\sin t$. Pour monter de 2 mm quand $t$ fait un tour ($2\pi$), il faut $z = c\,t$ avec

   $$c = \frac{2}{2\pi} = \frac{1}{\pi} \approx 0{,}318\text{ mm par radian}$$

   On en déduit :

   $$M(t) = \left(10\cos t \,;\; 10\sin t \,;\; \frac{t}{\pi}\right) \qquad 0 \le t \le 6\pi$$

2. **Longueur et durée.** La vitesse vaut $\vec{v} = (-10\sin t \,;\; 10\cos t \,;\; c)$, de norme constante :

   $$\|\vec{v}\| = \sqrt{100\sin^2 t + 100\cos^2 t + c^2} = \sqrt{100 + c^2} \approx \sqrt{100{,}101} \approx 10{,}005$$

   Un tour ($t$ de 0 à $2\pi$) mesure donc

   $$L_1 = 2\pi\,\|\vec{v}\| \approx 2\pi \times 10{,}005 \approx 62{,}86 \text{ mm}$$

   Les 3 tours mesurent $3 \times 62{,}86 \approx 188{,}6$ mm. À 400 mm/min, l'usinage dure

   $$\frac{188{,}6}{400} \approx 0{,}47 \text{ min} \approx 28 \text{ s}$$

3. **Courbure et torsion.** Avec $a = 10$ et $c = \frac{1}{\pi}$, on a $a^2 + c^2 \approx 100{,}101$ :

   $$\kappa = \frac{a}{a^2 + c^2} \approx \frac{10}{100{,}101} \approx 0{,}0999 \text{ mm}^{-1} \qquad R = \frac{1}{\kappa} = \frac{a^2 + c^2}{a} \approx 10{,}01 \text{ mm}$$

   $$\tau = \frac{c}{a^2 + c^2} \approx \frac{0{,}318}{100{,}101} \approx 0{,}0032 \text{ mm}^{-1}$$

   Le rayon de courbure, $\approx 10{,}01$ mm, est presque celui du cercle de base (10 mm) : vue de près, l'hélice tourne presque comme un cercle.

      La torsion est faible, environ 30 fois plus petite que la courbure : l'hélice sort lentement de son plan, puisqu'elle ne monte que de 2 mm pendant qu'elle parcourt 63 mm.

4. **Angle d'hélice.** C'est l'angle de la trajectoire avec le plan horizontal. Sur le tour déroulé, c'est l'angle du triangle rectangle :

   $$\tan\alpha = \frac{p}{2\pi a} = \frac{2}{62{,}83} \approx 0{,}0318 \qquad \alpha \approx 1{,}82°$$

**Sur le graphe.**

- **Hélice.** À gauche, l'hélice exacte sur 3 tours (le pas est dessiné 4 fois plus grand pour qu'on voie les spires).
- **Tour déroulé.** À droite, la base vaut $2\pi \times 10 \approx 62{,}83$ mm et la hauteur 2 mm (dessinée 10 fois plus grande) ; l'hypoténuse est la longueur d'un tour :

  $$L_1 = \sqrt{62{,}83^2 + 2^2} \approx 62{,}86 \text{ mm}$$

- **Interprétation.** Sur un cylindre déroulé, l'hélice devient une droite : 2 mm de montée ajoutent seulement 0,03 mm à un tour.

En FAO, ce calcul donne le temps de cycle ; la courbure, proche de $1/10$, dit que la machine doit tenir le même effort de virage que sur un cercle de rayon 10 mm, ce qui fixe l'avance maximale en interpolation.

::: demonstration

**Données.** Rayon $a = 10$ mm, pas $p = 2$ mm, 3 tours, avance 400 mm/min.

**Raisonnement.** Démonstration directe : la norme constante de la vitesse donne la longueur et la durée, puis les formules de l'hélice donnent courbure et torsion.

Pour monter de $p$ en un tour de $2\pi$, la montée par radian vaut :

$$c = \frac{p}{2\pi} = \frac{1}{\pi} \approx 0{,}318$$

On dérive $M(t) = (10\cos t \,; 10\sin t \,; c\,t)$ et on calcule la norme de la vitesse, avec $\sin^2 t + \cos^2 t = 1$ :

$$\|\vec{v}\| = \sqrt{100\sin^2 t + 100\cos^2 t + c^2} = \sqrt{100 + c^2} \approx 10{,}005$$

La norme est constante ; la longueur des 3 tours ($t$ de 0 à $6\pi$) est l'intégrale d'une constante, cette norme fois $6\pi$ :

$$L = 6\pi\sqrt{100 + c^2} \approx 6\pi \times 10{,}005 \approx 188{,}6 \text{ mm}$$

On divise par l'avance :

$$T = \frac{L}{400} \approx \frac{188{,}6}{400} \approx 0{,}47 \text{ min}$$

Avec $a^2 + c^2 \approx 100{,}101$, les formules de l'hélice donnent :

$$\kappa = \frac{a}{a^2 + c^2} \approx \frac{10}{100{,}101} \approx 0{,}0999 \text{ mm}^{-1} \qquad \tau = \frac{c}{a^2 + c^2} \approx \frac{0{,}318}{100{,}101} \approx 0{,}0032 \text{ mm}^{-1}$$

**Conclusion.** Trajectoire d'environ 188,6 mm en environ 0,47 min (28 s) ; $R = 1/\kappa \approx 10{,}01$ mm et $\tau \approx 0{,}0032$ mm⁻¹.

:::

```python run
from math import pi, sqrt, atan, degrees

RADIUS = 10  # mm
PITCH = 2  # mm per turn
TURNS = 3
FEED_RATE = 400  # mm/min
SECONDS_PER_MINUTE = 60

rise_per_radian = PITCH / (2 * pi)
speed = sqrt(RADIUS**2 + rise_per_radian**2)
length = 2 * pi * TURNS * speed
duration = length / FEED_RATE * SECONDS_PER_MINUTE
curvature_radius = (RADIUS**2 + rise_per_radian**2) / RADIUS
torsion = rise_per_radian / (RADIUS**2 + rise_per_radian**2)
helix_angle = degrees(atan(PITCH / (2 * pi * RADIUS)))
print(f"L = {length:.1f} mm ; durée = {duration:.0f} s ; R = {curvature_radius:.2f} mm")
print(f"τ = {torsion:.4f} /mm ; angle d'hélice = {helix_angle:.2f}°")
```


## Exercice 7 — Programmer le flanc d'une dent d'engrenage (exercice pivot : FAO)

**Difficulté : 5/5**

**Énoncé.** Le flanc d'une dent d'engrenage (module 2, 20 dents, angle de pression 20°) est une développante de cercle. Elle est tracée par le bout d'un fil qu'on déroule d'un cercle de base de rayon $r_b = 20\cos 20° \approx 18{,}79$ mm :

$$x(t) = r_b(\cos t + t\sin t) \qquad y(t) = r_b(\sin t - t\cos t)$$

Le flanc utile va du cercle de pied actif, de rayon 19,2 mm, au cercle de tête, de rayon 22 mm. On veut l'usiner en commande numérique par petits segments, avec une flèche, écart entre la corde et la courbe, d'au plus 0,005 mm.

![Exercice 7, le flanc d'une dent en développante de cercle (schéma à l'échelle, mm) : cercle de base de rayon rb = 20 cos 20° ≈ 18,79 ; le point M(t) est au bout du fil déroulé TM = rb t, tangent au cercle de base en T ; flanc actif du pied ρ = 19,2 à la tête ρ = 22, cercle primitif ρ = 20 ; tolérance de corde 0,005 mm](img/courbes-developpante.svg)

**Rappel.** Dans un [triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), le côté adjacent vaut l'hypoténuse fois le cosinus : c'est ainsi que $r_b = 20\cos 20°$. Le théorème de [Pythagore](pythagore-controle-equerre.md) relie les trois côtés ; dans un cercle de rayon $R$, une corde de longueur $c$ s'écarte de l'arc d'une flèche $e$ telle que $R^2 = (c/2)^2 + (R - e)^2$, soit $e \approx c^2 / (8R)$.

1. Calculer le vecteur vitesse et montrer que sa norme vaut $r_b\,t$.
2. Montrer que $OM^2 = r_b^2(1 + t^2)$ et que le rayon de courbure vaut $R = r_b\,t = \sqrt{\rho^2 - r_b^2}$, où $\rho = OM$.
3. Calculer la longueur du flanc utile.
4. Quel est le plus petit rayon de courbure du flanc utile ? En déduire la longueur maximale d'un segment et le nombre de segments à programmer.

**Solution**

1. **Vitesse.** $x' = r_b\,t\cos t$ et $y' = r_b\,t\sin t$ : $\lVert \vec{v} \rVert = r_b\,t$.
2. **Distance et courbure.** $OM^2 = r_b^2\left[(\cos t + t\sin t)^2 + (\sin t - t\cos t)^2\right] = r_b^2(1 + t^2)$. La courbure vaut $1 / (r_b\,t)$, donc $R = r_b\,t = \sqrt{\rho^2 - r_b^2}$ : c'est la longueur du fil déroulé.
3. **Longueur.** $L = \int r_b\,t\;\mathrm{d}t = r_b(t_a^2 - t_f^2)/2 = (22^2 - 19{,}2^2)/(2r_b) \approx 3{,}07$ mm.
4. **Segments.** Le plus petit rayon est au pied actif : $R = \sqrt{19{,}2^2 - r_b^2} \approx 3{,}93$ mm. La corde maximale vaut $\sqrt{8 \times 3{,}93 \times 0{,}005} \approx 0{,}396$ mm, d'où $3{,}07 / 0{,}396 \approx 7{,}7$ : il faut au moins 8 segments.

::: demonstration

**Données.** $r_b = 20\cos 20° \approx 18{,}794$ mm ; flanc utile de $\rho_f = 19{,}2$ à $\rho_a = 22$ mm ; flèche maximale 0,005 mm.

**On cherche.** La norme de la vitesse, le rayon de courbure, la longueur du flanc utile et le nombre de segments.

**Raisonnement.** Démonstration directe : dérivation des coordonnées, formule de la courbure, intégrale de longueur, puis Pythagore pour la flèche d'une corde.

**Étape 1, la vitesse.** On dérive $x$ : $r_b(-\sin t + \sin t + t\cos t) = r_b\,t\cos t$ ; de même $y' = r_b\,t\sin t$. La norme vaut $r_b\,t$, pour $t \geq 0$.

**Étape 2, la distance au centre.** On développe les deux carrés : les termes croisés $2t\cos t\sin t$ s'annulent, et il reste $(\cos^2 t + \sin^2 t)(1 + t^2)$, d'où $OM^2 = r_b^2(1 + t^2)$.

**Étape 3, la courbure.**

:::: calcul Rayon de courbure de la développante
- [3] On dérive encore : $x'' = r_b(\cos t - t\sin t)$ et $y'' = r_b(\sin t + t\cos t)$.
- [4] Le numérateur vaut $x'y'' - y'x'' = r_b^2\,t\left[\cos t(\sin t + t\cos t) - \sin t(\cos t - t\sin t)\right] = r_b^2\,t^2$.
- [4] La courbure vaut donc $r_b^2\,t^2 / (r_b\,t)^3 = 1 / (r_b\,t)$.
- [1] Avec $OM^2 = \rho^2 = r_b^2(1 + t^2)$, on obtient :

  $$R = r_b\,t = \sqrt{\rho^2 - r_b^2}$$

::::

**Étape 4, la longueur.** On intègre la vitesse : $L = \int_{t_f}^{t_a} r_b\,t\;\mathrm{d}t = r_b(t_a^2 - t_f^2)/2$. Comme $r_b^2\,t^2 = \rho^2 - r_b^2$, on obtient :

$$L = \frac{\rho_a^2 - \rho_f^2}{2\,r_b} = \frac{484 - 368{,}64}{2 \times 18{,}794} \approx 3{,}07$$

**Étape 5, les segments.** $R$ croît avec $\rho$ : le plus petit vaut $\sqrt{368{,}64 - 353{,}21} \approx 3{,}93$ au pied actif. Une corde de longueur $c$ y fait une flèche $c^2 / (8R)$. On impose $c^2 / (8 \times 3{,}93) \leq 0{,}005$ :

$$c \leq \sqrt{8 \times 3{,}93 \times 0{,}005} \approx 0{,}396$$

Le nombre de segments vaut au moins $3{,}07 / 0{,}396 \approx 7{,}7$, arrondi à 8.

**Conclusion.** Le rayon de courbure du flanc va de 3,93 mm au pied actif à 11,44 mm en tête ; le flanc utile mesure 3,07 mm et demande au moins 8 segments de 0,396 mm au plus.

:::

```python run
from math import ceil, cos, radians, sqrt

PITCH_RADIUS = 20        # mm
PRESSURE_ANGLE = 20      # degrees
FOOT_RADIUS = 19.2       # mm, start of the useful flank
TIP_RADIUS = 22          # mm
CHORD_TOLERANCE = 0.005  # mm

base = PITCH_RADIUS * cos(radians(PRESSURE_ANGLE))


def curvature_radius(rho):
    """Radius of curvature of the involute at distance rho from the centre."""
    return sqrt(rho**2 - base**2)


def fr(value, digits=2):
    """Number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",")


length = (TIP_RADIUS**2 - FOOT_RADIUS**2) / (2 * base)
smallest = curvature_radius(FOOT_RADIUS)
chord = sqrt(8 * smallest * CHORD_TOLERANCE)
print(f"rb = {fr(base, 3)} mm ; flanc utile L = {fr(length)} mm")
for rho in (FOOT_RADIUS, PITCH_RADIUS, TIP_RADIUS):
    print(f"ρ = {fr(rho, 1)} : R = {fr(curvature_radius(rho))} mm")
print(f"corde maxi {fr(chord, 3)} mm -> {ceil(length / chord)} segments")
```

![Exercice 7, résultats à l'échelle : le rayon de courbure en M(t) est la longueur du fil, R = rb t = √(ρ² − rb²) : ≈ 3,93 mm au pied actif (ρ = 19,2), ≈ 6,84 mm au primitif (ρ = 20), ≈ 11,44 mm en tête (ρ = 22) ; longueur du flanc actif (22² − 19,2²) / (2 rb) ≈ 3,07 mm ; corde maximale √(8 × 3,93 × 0,005) ≈ 0,396 mm, donc 8 segments](img/courbes-developpante-graphe.svg)

**Sur le graphe.**

- **Fils déroulés.** Chaque segment coloré part du cercle de base, tangent à lui, et arrive sur le flanc : sa longueur est le rayon de courbure en ce point.
- **Flanc utile.** Le trait bleu épais va du pied actif (orange) à la tête (rouge) ; il est de plus en plus plat en s'éloignant du centre.
- **Interprétation.** C'est près du pied que le flanc tourne le plus : c'est là que la tolérance de corde fixe la longueur des segments.

**Décision : on programme le flanc utile en 8 segments au moins, de 0,396 mm au plus, le pas étant fixé par le rayon de courbure du pied actif (3,93 mm) ; plus haut, les mêmes segments respectent la tolérance avec de la marge.**

# Ce qu'il faut retenir

- Une courbe paramétrée est un point qui bouge.
  - $\boldsymbol{M(t) = \big(x(t) \,;\, y(t)\big)}$
- La vitesse est tangente à la trajectoire.
  - $\boldsymbol{\vec{v}(t) = \big(x'(t) \,;\, y'(t)\big)}$
- La longueur est la somme des petits segments, l'aire sous la vitesse.
  - $\boldsymbol{L = \displaystyle\int_a^b \sqrt{x'^2 + y'^2}\;\mathrm{d}t}$
- Les coordonnées polaires repèrent par une distance et un angle.
  - $\boldsymbol{x = r\cos\theta}$
  - $\boldsymbol{y = r\sin\theta}$
- La courbure mesure à quel point la courbe tourne ; le rayon de courbure est son inverse.
  - $\boldsymbol{\kappa = \dfrac{|x'y'' - y'x''|}{(x'^2 + y'^2)^{3/2}}}$
  - $\boldsymbol{R = 1/\kappa}$
- Hélice de rayon $a$ et de pas $p$ :
  - $\boldsymbol{p = 2\pi c}$
  - $\boldsymbol{\kappa = \dfrac{a}{a^2 + c^2}}$
  - $\boldsymbol{\tau = \dfrac{c}{a^2 + c^2}}$
- Image mentale : le centre de la fraise qui suit sa trajectoire, et le cercle qui épouse la courbe dans chaque virage.
- En GMP : rayon d'outil maximal, profil de came, longueur de trajectoire et temps d'usinage, interpolation hélicoïdale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la tangente, l'avance | vitesse $(x' \,; y')$ | Exercice 2 |
| Mesurer une trajectoire | $\int \sqrt{x'^2 + y'^2}\,\mathrm{d}t$, ou en Python | Exemple travaillé, exercice 2 |
| Choisir un rayon de fraise ou de galet | minimum du rayon de courbure | Exemple travaillé, exercice 3 |
| Décrire une came | coordonnées polaires $r(\theta)$ | Les formules, Exercice 4 |
| Contourner un arc de cercle | vitesse de norme constante, $L = R\,\theta$ | Exercice 1 |
| Mesurer une trajectoire sans primitive | méthode des rectangles en Python | Exercice 5 |
| Découper un profil en segments | flèche $e \approx c^2 / (8R)$ au plus petit rayon | Exercice 7 |
| Programmer un filetage à la fraise | hélice, pas, longueur par le déroulé | Exercice 6 |

# Ressources et liens

- [YouTube — courbes paramétrées, cours et exemples](https://www.youtube.com/results?search_query=courbes+param%C3%A9tr%C3%A9es+cours)
- [YouTube — longueur d'arc d'une courbe paramétrée](https://www.youtube.com/results?search_query=longueur+d%27arc+courbe+param%C3%A9tr%C3%A9e)
- [YouTube — rayon de courbure, cercle osculateur](https://www.youtube.com/results?search_query=rayon+de+courbure+cercle+osculateur)
- [YouTube — interpolation hélicoïdale, fraisage de filetage](https://www.youtube.com/results?search_query=interpolation+h%C3%A9lico%C3%AFdale+filetage+fraisage)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
