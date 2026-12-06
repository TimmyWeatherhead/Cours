---
titre: Courbes paramétrées (F411) : trajectoires, longueur, courbure
niveau: avance
classe: BAC+2
tags: [but-gmp, F411, courbe paramétrée, coordonnées polaires, longueur d'arc, courbure, torsion, hélice, CAO, FAO]
ordre: 10
resume: Décrire une trajectoire par un point qui bouge, calculer sa vitesse et sa longueur, mesurer à quel point elle tourne (courbure) pour choisir un rayon de fraise ou de galet, et suivre une hélice en interpolation hélicoïdale.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F411 (S4)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [dérivées et différentielles (F111)](../fil-1-linearite/derivees-differentielles.md) (fil 1) · [calcul intégral (F211)](../fil-1-linearite/calcul-integral.md) (fil 1) · [algèbre linéaire (F212)](algebre-lineaire.md) · **Sert à** : CAO (profils, raccordements), FAO (trajectoires d'outil, interpolation hélicoïdale), cames, métrologie de forme

# Ce que la notion représente

## Une courbe décrite par un point qui bouge

Jusqu'ici, une courbe était le graphe d'une fonction : à chaque $x$, une seule hauteur $y = f(x)$. Beaucoup de formes de l'atelier ne s'écrivent pas ainsi. Le contour d'une poche elliptique revient sur lui-même : au-dessus d'un même $x$, il y a deux points. Une hélice de filetage tourne autour d'un axe et monte en même temps.

On change de point de vue : on regarde un **point qui se déplace**, comme le centre d'une fraise qui suit sa trajectoire. À chaque instant $t$, le point a une position :

$$M(t) = \big(x(t) \,;\, y(t)\big)$$

Les deux coordonnées sont deux fonctions ordinaires du même **paramètre** $t$. C'est une **courbe paramétrée**. Le paramètre est souvent un temps, mais pas toujours : ce peut être un angle, ou n'importe quel nombre qui fait avancer le point.

## La vitesse : une flèche tangente

Si on dérive chaque coordonnée, on obtient le **vecteur vitesse** :

$$\vec{v}(t) = \big(x'(t) \,;\, y'(t)\big)$$

Il est **tangent** à la trajectoire et pointe dans le sens du mouvement (dessin 1). Sa longueur $\|\vec{v}\|$ est la vitesse au sens courant, celle que la machine appelle l'**avance**.

![1. Un point M(t) parcourt une ellipse x = 40 cos t, y = 20 sin t ; ses positions à t = 0 ; 0,5 ; 1 ; 1,5 ; 2 et 2,5, et à chaque fois la flèche vitesse, tangente à la courbe. 2. Les deux fonctions x(t) = 40 cos t et y(t) = 20 sin t tracées en fonction de t](img/courbes-trajectoire.svg)

**Ce que cela représente.** À gauche, la trajectoire dans le plan ; à droite, ce que fait chaque coordonnée au cours du temps. Le point de départ, en $t = 0$, est $(40 \cos 0 \,;\, 20 \sin 0) = (40 \,; 0)$ : le bout droit de l'ellipse. En

$$t = \frac{\pi}{2} \approx 1{,}57$$

il est en $(0 \,; 20)$, en haut. La courbe de gauche se lit en suivant les deux courbes de droite en même temps.

## La longueur : additionner des petits segments

Pour mesurer la longueur d'une trajectoire, on la remplace par des segments. Sur un petit intervalle de temps $\mathrm{d}t$, le point avance de $\mathrm{d}x = x'(t)\,\mathrm{d}t$ et monte de $\mathrm{d}y = y'(t)\,\mathrm{d}t$. Le petit segment parcouru est l'hypoténuse d'un triangle rectangle (Pythagore) :

$$\mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \sqrt{x'(t)^2 + y'(t)^2}\;\mathrm{d}t$$

La longueur est la somme de tous ces petits segments : une intégrale.

## Les coordonnées polaires : distance et angle

Pour une came, un engrenage ou un perçage en couronne, il est plus naturel de repérer un point par sa **distance** $r$ au centre et son **angle** $\theta$. Ce sont les **coordonnées polaires**. Une courbe polaire donne la distance en fonction de l'angle, $r = r(\theta)$ : c'est une courbe paramétrée dont le paramètre est l'angle.

## La courbure : à quel point la courbe tourne

Sur une droite, la direction ne change pas. Sur un petit cercle, elle change vite ; sur un grand cercle, lentement. En chaque point d'une courbe, on cherche le cercle qui l'**épouse** le mieux, le **cercle osculateur**. Son rayon $R$ est le **rayon de courbure**, et la **courbure** est $\kappa = 1/R$.

C'est la grandeur clé de la FAO : une fraise de rayon $r$ ne peut pas entrer dans un creux dont le rayon de courbure est plus petit que $r$. La courbure dit où la forme est **la plus serrée**.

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

# Les formules

## Vitesse et longueur d'arc

Pour $M(t) = (x(t) \,;\, y(t))$, $t$ allant de $a$ à $b$ :

$$\vec{v}(t) = \begin{pmatrix} x'(t) \\ y'(t) \end{pmatrix} \qquad \|\vec{v}(t)\| = \sqrt{x'(t)^2 + y'(t)^2}$$

$$L = \int_a^b \sqrt{x'(t)^2 + y'(t)^2}\;\mathrm{d}t$$

Pour le graphe d'une fonction, $y = f(x)$, on prend $x$ comme paramètre ($x' = 1$, $y' = f'(x)$) :

$$L = \int_a^b \sqrt{1 + f'(x)^2}\;\mathrm{d}x$$

**Ce que cela représente.** On remplace la courbe par une ligne brisée (dessin 1). Avec 4 segments, la longueur est un peu trop courte, car un segment coupe toujours au plus court ; avec 40 ou 400 segments, on s'approche de la vraie longueur. Le zoom (dessin 2) montre un seul petit segment : il avance de $\mathrm{d}x$, monte de $\mathrm{d}y$, et sa longueur est l'hypoténuse $\mathrm{d}s$. L'intégrale additionne ces hypoténuses, comme l'intégrale du lycée additionnait des rectangles.

![1. L'arc x = t², y = (2/3)t³ pour t de 0 à √3, et une ligne brisée de 4 segments qui l'approche : 4,66 au lieu de 14/3 ≈ 4,67. 2. Zoom sur un petit morceau : le segment ds est l'hypoténuse du triangle de côtés dx = x′(t) dt et dy = y′(t) dt](img/courbes-longueur.svg)

Il y a une deuxième lecture, très utile : $\|\vec{v}(t)\|$ est une vitesse, et la distance parcourue est l'**aire sous la courbe de la vitesse**, exactement comme en physique. L'exercice 1 le montre sur un graphe.

## Coordonnées polaires

Un point à la distance $r$ du centre, dans la direction $\theta$, a pour coordonnées :

$$x = r\cos\theta \qquad y = r\sin\theta$$

Dans l'autre sens :

$$r = \sqrt{x^2 + y^2} \qquad \tan\theta = \frac{y}{x}$$

Pour une courbe polaire $r(\theta)$, le petit segment s'écrit $\mathrm{d}s = \sqrt{r^2 + r'^2}\;\mathrm{d}\theta$ : le terme $r\,\mathrm{d}\theta$ est l'arc parcouru en tournant, le terme $r'\,\mathrm{d}\theta$ celui parcouru en s'éloignant du centre.

**Ce que cela représente.** À gauche, le point M est à la distance $r$ du centre, dans la direction $\theta$ ; ses coordonnées sont les projections $r\cos\theta$ et $r\sin\theta$ (le triangle rectangle du cours de trigonométrie). À droite, une came en **spirale d'Archimède** : $r = 20 + \frac{10}{\pi}\,\theta$. En $\theta = 0$, $r = 20$ ; en $\theta = \frac{\pi}{2}$, $r = 20 + 5 = 25$ ; en $\theta = \pi$, $r = 30$. Le rayon grandit **régulièrement** avec l'angle : un poussoir appuyé sur cette came monte de 10 mm à vitesse constante pendant un demi-tour, puis retombe.

![1. Le point M repéré par sa distance r et son angle θ, avec ses projections r cos θ et r sin θ. 2. Une came en spirale r = 20 + 10θ/π : r = 20 en θ = 0, 25 en θ = π/2, 30 en θ = π, puis un arc de cercle de rayon 20](img/courbes-polaire.svg)

## Courbure et rayon de courbure

Pour une courbe paramétrée :

$$\kappa = \frac{|x'\,y'' - y'\,x''|}{\left(x'^2 + y'^2\right)^{3/2}} \qquad R = \frac{1}{\kappa}$$

Pour le graphe d'une fonction $y = f(x)$ :

$$\kappa = \frac{|f''(x)|}{\left(1 + f'(x)^2\right)^{3/2}}$$

Le numérateur mesure à quel point la direction change (il fait intervenir les dérivées secondes, l'accélération) ; le dénominateur ramène ce changement à la distance parcourue, pour que le résultat ne dépende pas de la vitesse à laquelle on parcourt la courbe.

**Ce que cela représente.** En trois points de l'ellipse, on a tracé le cercle qui l'épouse. Au bout de l'ellipse, la courbe tourne fort : le cercle est petit, $R = 10$ mm. Au milieu du grand côté, elle est presque droite : le cercle est grand, $R = 80$ mm. Entre les deux, $R \approx 39{,}5$ mm. Le centre du cercle est toujours du côté **intérieur** du virage, sur la perpendiculaire à la tangente. Ces trois valeurs sont calculées dans l'exemple travaillé.

![Une ellipse et trois cercles osculateurs : petit au bout de l'ellipse (R = 10), grand au milieu du grand côté (R = 80), moyen entre les deux (R ≈ 39,5)](img/courbes-courbure.svg)

## Courbes de l'espace : courbure et torsion

Pour $M(t) = (x(t) \,;\, y(t) \,;\, z(t))$, on note $\vec{v} = M'$ et $\vec{a} = M''$. Avec le produit vectoriel $\wedge$ du cours sur les [torseurs](torseurs-statique.md) :

$$\kappa = \frac{\|\vec{v} \wedge \vec{a}\|}{\|\vec{v}\|^3}$$

$$\tau = \frac{(\vec{v} \wedge \vec{a}) \cdot M'''}{\|\vec{v} \wedge \vec{a}\|^2}$$

Pour l'**hélice** de rayon $a$ qui monte de $c$ par radian, $M(t) = (a\cos t \,;\, a\sin t \,;\, c\,t)$, le calcul donne des valeurs constantes :

$$\kappa = \frac{a}{a^2 + c^2} \qquad \tau = \frac{c}{a^2 + c^2}$$

Le **pas** est la montée sur un tour : $p = 2\pi c$.

**Ce que cela représente.** Si on déroule le cylindre sur lequel l'hélice est enroulée, un tour d'hélice devient l'**hypoténuse** d'un triangle rectangle : la base est le tour du cylindre, $2\pi a$, la hauteur est le pas $p$ (dessin 2 de l'exercice 3). La pente de cette hypoténuse est constante : l'hélice monte toujours au même rythme, et sa torsion est constante. Si $c = 0$, le triangle est plat, l'hélice redevient un cercle : $\kappa = 1/a$ et $\tau = 0$.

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

$$R = \frac{(800 + 200)^{3/2}}{800} = \frac{31\,623}{800} \approx 39{,}5 \text{ mm}$$

**Étape 4, conclure pour la fraise.** Le plus petit rayon de courbure vaut 10 mm, aux deux bouts. Une fraise de rayon 10 mm (diamètre 20) y touche juste le contour ; une fraise plus grosse laisserait de la matière dans les bouts. On choisit en pratique un diamètre un peu plus petit, par exemple 16 mm, pour ne pas usiner au rayon limite.

![1. La poche elliptique 80 × 40 mm avec une fraise de rayon 10 mm au bout et le cercle osculateur de rayon 80 au milieu du grand côté. 2. Le rayon de courbure R(t) de 0 à 2π : minimum 10 en t = 0, π et 2π, maximum 80 en t = π/2 et 3π/2, 39,5 en t = π/4](img/courbes-ex.svg)

**Sur le graphe.** À gauche, la fraise de rayon 10 mm est dessinée au bout de la poche : son contour se confond avec celui de l'ellipse sur une petite longueur, c'est le cercle osculateur. Le grand cercle en pointillés, de rayon 80, épouse le milieu du grand côté, presque droit. À droite, la courbe exacte de $R(t)$ : elle descend à 10 aux bouts ($t = 0$, $\pi$, $2\pi$) et monte à 80 au milieu des grands côtés ($t = \frac{\pi}{2}$, $\frac{3\pi}{2}$), en passant par 39,5 en $t = \frac{\pi}{4}$. Le plus gros rayon de fraise se lit au **minimum** de cette courbe, la ligne orange.

**Étape 5, la longueur du contour.** La formule donne

$$L = \int_0^{2\pi} \sqrt{1\,600\sin^2 t + 400\cos^2 t}\;\mathrm{d}t$$

Cette intégrale n'a pas de primitive simple : c'est un cas courant, et on la calcule **numériquement**, en additionnant des petits segments (fil 5).

```python run
from math import cos, sin, pi, hypot

def longueur(n):
    """Somme des longueurs de n segments posés sur l'ellipse."""
    total = 0.0
    for k in range(n):
        t1, t2 = 2*pi*k/n, 2*pi*(k+1)/n
        dx = 40*cos(t2) - 40*cos(t1)
        dy = 20*sin(t2) - 20*sin(t1)
        total += hypot(dx, dy)
    return total

for n in (8, 100, 10000):
    print(f"{n:>6} segments : L ≈ {longueur(n):.2f} mm")
```

Avec 8 segments, on trouve 189,00 mm ; avec 10 000, 193,77 mm. Le contour mesure environ **193,8 mm**. À une avance de 600 mm/min, un tour de contour prend $193{,}8 / 600 \approx 0{,}32$ min, soit environ 19 s.

# Pièges classiques

> **Piège classique** : prendre le paramètre $t$ pour l'angle polaire. Sur l'ellipse $x = 40\cos t$, $y = 20\sin t$, le point de paramètre $t = \frac{\pi}{4}$ est $(28{,}3 \,; 14{,}1)$, dont l'angle vu du centre vaut
>
> $$\arctan\frac{14{,}1}{28{,}3} \approx 26{,}6°$$
>
> pas 45°. Sur un cercle les deux coïncident ; sur une ellipse, non.

> **Piège n°2** : additionner les vitesses au lieu de les combiner. La longueur se calcule avec $\sqrt{x'^2 + y'^2}$, jamais avec $|x'| + |y'|$ : on additionne les petits déplacements comme les côtés d'un triangle rectangle (Pythagore), pas comme des nombres.

> **Piège n°3** : confondre courbure et rayon. Une **grande** courbure correspond à un **petit** rayon, là où la forme est la plus serrée. Pour choisir un outil, on cherche le **minimum** du rayon de courbure, donc le **maximum** de la courbure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Longueur d'un arc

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

   Contrôle de bon sens : la corde, en ligne droite de $(0 \,; 0)$ à $(3 \,; 3{,}46)$, mesure $\sqrt{9 + 12} = \sqrt{21} \approx 4{,}58$. L'arc est un peu plus long, ce qui est logique : la ligne droite est le plus court chemin.

![1. L'arc de (0 ; 0) à (3 ; 2√3), le point de paramètre t = 1 en (1 ; 2/3) et sa vitesse (2 ; 2). 2. La courbe de la vitesse v(t) = 2t √(1 + t²) : elle vaut 2√2 en t = 1 et 4√3 en t = √3 ; l'aire dessous, de 0 à √3, vaut 14/3](img/courbes-ex1.svg)

**Sur le graphe.** À gauche, l'arc exact, tracé à partir de $x = t^2$ et $y = \frac{2}{3}t^3$, avec la flèche vitesse $(2 \,; 2)$ en $t = 1$, tangente à la courbe. À droite, la courbe de la vitesse $v(t) = 2t\sqrt{1 + t^2}$ : elle vaut $2\sqrt{2} \approx 2{,}83$ en $t = 1$ et $2\sqrt{3} \times 2 = 4\sqrt{3} \approx 6{,}93$ en $t = \sqrt{3}$. L'aire orange sous cette courbe, de 0 à $\sqrt{3}$, est exactement l'intégrale calculée, $\frac{14}{3}$ : la longueur de l'arc est la **distance parcourue**, l'aire sous la vitesse.

## Exercice 2 — Rayon de courbure d'un profil de came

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

2. **Galet.** Le profil est le plus serré au fond, en $x = 0$, avec $R = 20$ mm : c'est le minimum de $R(x)$, car $1 + \frac{x^2}{400}$ est le plus petit en $x = 0$. Un galet de rayon 20 mm épouse juste le fond ; plus gros, il resterait coincé sur les flancs sans toucher le fond. Un galet de rayon **15 mm** convient : il touche le fond en un seul point et laisse une marge de 5 mm.

![1. Le profil y = x²/40, le cercle osculateur de rayon 20 au fond, celui de rayon 56,6 en x = 20, et un galet de rayon 15 posé au fond. 2. La courbe R(x) = 20 (1 + x²/400)^(3/2) : minimum 20 en x = 0, 56,6 en x = ±20, 117 en x = 30, et la ligne du galet à 15](img/courbes-ex2.svg)

**Sur le graphe.** À gauche, la parabole exacte $y = \frac{x^2}{40}$. Le cercle orange de rayon 20, centré en $(0 \,; 20)$, épouse le fond ; le cercle violet de rayon 56,6 épouse la courbe en $x = 20$, où elle est plus ouverte ; le galet vert de rayon 15 tient dans le fond. À droite, la courbe exacte de $R(x)$, symétrique : elle est la plus basse en $x = 0$ (20 mm) et monte vite sur les côtés. Le galet convient tant que son rayon reste sous le minimum de cette courbe : la ligne verte, à 15, est bien en dessous.

## Exercice 3 — Interpolation hélicoïdale (exercice pivot : FAO)

**Énoncé.** Pour fileter un alésage à la fraise, la commande numérique fait suivre au centre de l'outil une **hélice** : un cercle de rayon 10 mm autour de l'axe de l'alésage, en montant de 2 mm (le pas du filetage) à chaque tour. On fait 3 tours, avec une avance de 400 mm/min.

![1. Le centre de la fraise suit une hélice de rayon 10 mm et de pas 2 mm autour de l'axe z, sur 3 tours, à partir du point de départ. 2. Un tour déroulé à plat : un triangle rectangle de base 62,83 mm et de hauteur 2 mm, d'hypoténuse 62,86 mm, avec l'angle d'hélice α ≈ 1,82°](img/courbes-helice.svg)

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

   $$\|\vec{v}\| = \sqrt{100\sin^2 t + 100\cos^2 t + c^2} = \sqrt{100 + 0{,}101} \approx 10{,}005$$

   Un tour ($t$ de 0 à $2\pi$) mesure donc

   $$L_1 = 2\pi \times 10{,}005 \approx 62{,}86 \text{ mm}$$

   Les 3 tours mesurent $3 \times 62{,}86 \approx 188{,}6$ mm. À 400 mm/min, l'usinage dure

   $$\frac{188{,}6}{400} \approx 0{,}47 \text{ min} \approx 28 \text{ s}$$

3. **Courbure et torsion.** Avec $a = 10$ et $c = \frac{1}{\pi}$, on a $a^2 + c^2 \approx 100{,}101$ :

   $$\kappa = \frac{10}{100{,}101} \approx 0{,}0999 \text{ mm}^{-1} \qquad R = \frac{1}{\kappa} \approx 10{,}01 \text{ mm}$$

   $$\tau = \frac{0{,}318}{100{,}101} \approx 0{,}0032 \text{ mm}^{-1}$$

   Le rayon de courbure, 10,01 mm, est presque celui du cercle de base (10 mm) : vue de près, l'hélice tourne presque comme un cercle. La torsion est faible, environ 30 fois plus petite que la courbure : l'hélice sort lentement de son plan, puisqu'elle ne monte que de 2 mm pendant qu'elle parcourt 63 mm.

4. **Angle d'hélice.** C'est l'angle de la trajectoire avec le plan horizontal. Sur le tour déroulé, c'est l'angle du triangle rectangle :

   $$\tan\alpha = \frac{p}{2\pi a} = \frac{2}{62{,}83} \approx 0{,}0318 \qquad \alpha \approx 1{,}82°$$

**Sur le graphe.** À gauche, l'hélice exacte, tracée à partir de $M(t)$ sur 3 tours (le pas est dessiné 4 fois plus grand pour qu'on voie les spires). À droite, un tour déroulé à plat : la base est le tour du cercle, $2\pi \times 10 \approx 62{,}83$ mm, la hauteur est le pas, 2 mm (dessinée 10 fois plus grande). L'hypoténuse est la longueur d'un tour :

$$L_1 = \sqrt{62{,}83^2 + 2^2} = \sqrt{3\,947{,}8 + 4} \approx 62{,}86 \text{ mm}$$

C'est la même valeur que l'intégrale : sur un cylindre déroulé, l'hélice devient une droite, et sa longueur se calcule par Pythagore. C'est aussi pourquoi le pas ne change presque pas la longueur : 2 mm de montée ajoutent seulement 0,03 mm à un tour de 62,83 mm.

En FAO, ce calcul donne le temps de cycle ; la courbure, proche de $1/10$, dit que la machine doit tenir le même effort de virage que sur un cercle de rayon 10 mm, ce qui fixe l'avance maximale en interpolation.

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
| Trouver la tangente, l'avance | vitesse $(x' \,; y')$ | Exercice 1 |
| Mesurer une trajectoire | $\int \sqrt{x'^2 + y'^2}\,\mathrm{d}t$, ou en Python | Exemple travaillé, exercice 1 |
| Choisir un rayon de fraise ou de galet | minimum du rayon de courbure | Exemple travaillé, exercice 2 |
| Décrire une came | coordonnées polaires $r(\theta)$ | Les formules |
| Programmer un filetage à la fraise | hélice, pas, longueur par le déroulé | Exercice 3 |

# Ressources et liens

- [YouTube — courbes paramétrées, cours et exemples](https://www.youtube.com/results?search_query=courbes+param%C3%A9tr%C3%A9es+cours)
- [YouTube — longueur d'arc d'une courbe paramétrée](https://www.youtube.com/results?search_query=longueur+d%27arc+courbe+param%C3%A9tr%C3%A9e)
- [YouTube — rayon de courbure, cercle osculateur](https://www.youtube.com/results?search_query=rayon+de+courbure+cercle+osculateur)
- [YouTube — interpolation hélicoïdale, fraisage de filetage](https://www.youtube.com/results?search_query=interpolation+h%C3%A9lico%C3%AFdale+filetage+fraisage)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
