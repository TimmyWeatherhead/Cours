---
titre: Changement de base : multiplier par eⁱᶿ, c'est tourner
niveau: intermediaire
classe: Terminale
tags: [terminale, complexes, rotation, base, trigonométrie, matrices, repère pièce, fao]
ordre: 7
resume: Une base, c'est deux flèches ; changer de base, c'est tourner la boussole, pas le point. Multiplier par i fait un quart de tour, multiplier par eⁱᶿ tourne de θ, et les arguments s'additionnent. C'est le calcul qui relie les cotes de la pièce aux cotes de la machine quand la pièce est posée de travers.
---

> **Fil rouge 2 (géométrie & vecteurs)** et **3 (trigonométrie)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [repères et vecteurs](reperes-vecteurs.md) · [nombres complexes](../fil-3-trigonometrie/nombres-complexes.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [torseurs et statique](torseurs-statique.md), [algèbre linéaire](algebre-lineaire.md), changements de repère en FAO et robotique (BUT)

# Ce que la notion représente

## Une base, c'est deux flèches

Pour lire les coordonnées d'un point, il faut une **base** : deux flèches de longueur 1, perpendiculaires, $\vec{e}_1$ et $\vec{e}_2$. Les coordonnées $(x \,; y)$ disent combien de fois avancer selon $\vec{e}_1$, puis selon $\vec{e}_2$. Une base est une **boussole** : elle donne les directions de lecture.

## Changer de base : le point reste, la lecture change

Sur une fraiseuse, la machine a sa base (axes X et Y de la table). Une pièce posée de travers a la sienne, tournée d'un angle $\theta$. Un trou de la pièce est **un seul point physique**, mais il a deux jeux de coordonnées : celles du dessin de la pièce et celles de la machine. Changer de base, c'est passer de l'un à l'autre, sans bouger le trou.

## Le nombre i est un quart de tour

Dans le plan complexe, le point $(x \,; y)$ s'écrit $z = x + iy$. Multiplier par $i$ envoie $1$ sur $i$ (la flèche horizontale devient verticale), puis $i$ sur $i^2 = -1$ (encore un quart de tour). Multiplier par $i$, c'est **tourner de 90°**.

## Multiplier par eⁱᶿ : tourner de θ

Le complexe $e^{i\theta} = \cos\theta + i\sin\theta$ est le point du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) à l'angle $\theta$. Multiplier par lui fait tourner de $\theta$ sans rien allonger (son module vaut 1). Et comme les arguments s'additionnent, enchaîner deux rotations revient à **additionner les angles**. C'est exactement la [matrice de rotation](matrices-rotations.md), écrite en une seule multiplication.

```mermaid
flowchart TB
    B["Base de la pièce,<br/>tournée de θ"] --> Z["Point lu dans la pièce :<br/>z = x + iy"]
    Z --> M["× eⁱᶿ"]
    M --> W["Même point lu<br/>dans la machine : z′"]
    W --> N["× e⁻ⁱᶿ :<br/>retour à la pièce"]
    R["Matrice R(θ) :<br/>le même calcul"] --> M
```

> **À retenir** : une base = deux flèches. Changer de base, c'est tourner la boussole, pas le point. **Multiplier par $e^{i\theta}$, c'est tourner de $\theta$.**

# Les formules

## La base tournée et le changement de coordonnées

La base de la pièce est la base de la machine tournée de $\theta$ :

$$\vec{e}_1\,' = e^{i\theta} \times 1 = \cos\theta + i\sin\theta \qquad \vec{e}_2\,' = e^{i\theta} \times i = -\sin\theta + i\cos\theta$$

Un point de coordonnées $(x \,; y)$ dans la base de la pièce vaut $x\,\vec{e}_1\,' + y\,\vec{e}_2\,' = (x + iy)\,e^{i\theta}$. Ses coordonnées machine sont donc :

$$z' = z \cdot e^{i\theta}$$

$$x' = x\cos\theta - y\sin\theta \qquad y' = x\sin\theta + y\cos\theta$$

Et pour revenir de la machine à la pièce :

$$z = z' \cdot e^{-i\theta}$$

**Ce que cela représente.** Sur le dessin, $\theta = 30°$ et le point $M$ a pour coordonnées $(2 \,; 1)$ dans la base de la pièce (flèches orange). Lu dans la base de la machine (flèches grises), c'est

$$z' = (2 + i)(0{,}866 + 0{,}5\,i) = (1{,}732 - 0{,}5) + (1 + 0{,}866)\,i \approx 1{,}232 + 1{,}866\,i$$

Le point n'a pas bougé : seules les directions de lecture ont changé.

![Les axes de la machine et ceux de la pièce tournés de 30° ; le point M se lit (2 ; 1) en avançant de 2 sur e₁′ puis de 1 sur e₂′, et (1,232 ; 1,866) dans les axes de la machine](img/cb-base.svg)

## Le nombre i, quart de tour

$$i \times 1 = i \qquad i \times i = -1 \qquad i\,(x + iy) = -y + ix$$

**Ce que cela représente.** Sur le dessin, les quatre points $1$, $i$, $-1$, $-i$ du cercle unité se suivent par quarts de tour. Le point $1 + 2i$, multiplié par $i$, donne

$$i\,(1 + 2i) = i + 2i^2 = -2 + i$$

c'est le même point tourné de 90°, à la même distance $\sqrt{5}$ de l'origine.

![Le cercle unité et les points 1, i, −1, −i reliés par des quarts de tour ; le point 1 + 2i et son image −2 + i après multiplication par i, à angle droit](img/cb-i.svg)

## Les arguments s'additionnent

$$r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}$$

Multiplier par $r\,e^{i\theta}$ allonge de $r$ et tourne de $\theta$.

**Ce que cela représente.** Sur le dessin, $z_1 = 2\,e^{i\,20°}$ et $z_2 = 1{,}5\,e^{i\,40°}$. Leur produit a pour module $2 \times 1{,}5 = 3$ et pour argument $20° + 40° = 60°$ : $z_1 z_2 = 3\,e^{i\,60°} = 1{,}5 + 2{,}598\,i$.

![Les flèches z₁ (module 2, angle 20°), z₂ (module 1,5, angle 40°) et leur produit (module 3, angle 60°)](img/cb-produit.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $z = x + iy$ | le point lu dans la base de la pièce | cote du dessin de définition |
| $e^{i\theta}$ | opérateur de rotation, module 1 | pièce posée à $\theta$ sur la table |
| $z' = z\,e^{i\theta}$ | le même point lu dans la base de la machine | cote à programmer |
| $e^{-i\theta}$ | opération inverse | relire un palpage dans le repère pièce |
| $\lvert z' \rvert = \lvert z \rvert$ | la rotation conserve les distances | contrôle de cohérence d'un calcul |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cercle trigo,<br/>complexes (fil 3)"] --> B["Changement de base<br/>par eⁱᶿ"]
    M["Matrices :<br/>R(θ)"] --> B
    B --> T["Torseurs :<br/>changer de point,<br/>de repère"]
    B --> F["FAO, robotique :<br/>repère pièce et machine"]
```

Le chapitre [matrices et rotations](matrices-rotations.md) tournait les vecteurs avec $R(\theta)$ ; ici, le même geste s'écrit en **une multiplication complexe** : $x' = x\cos\theta - y\sin\theta$ et $y' = x\sin\theta + y\cos\theta$ sont exactement les lignes de $R(\theta)\,\vec{v}$. Les complexes sont plus rapides en 2D ; en 3D, ils ne suffisent plus et on revient aux matrices $3 \times 3$ de l'[algèbre linéaire](algebre-lineaire.md). Les [torseurs](torseurs-statique.md) utilisent ces changements de repère pour écrire un même effort dans plusieurs repères.

# Exemple travaillé

**Le repère pièce est tourné de 90° par rapport au repère machine (mêmes origines). Un trou est coté $z = 3 + 2i$ dans le repère pièce. Quelles sont ses cotes machine ?**

**Étape 1, l'opérateur de rotation.**

$$e^{i\,90°} = \cos 90° + i\sin 90° = i$$

**Étape 2, multiplier.**

$$z' = (3 + 2i) \times i = 3i + 2i^2 = -2 + 3i$$

**Étape 3, vérifier avec les formules réelles.**

$$x' = 3\cos 90° - 2\sin 90° = -2 \qquad y' = 3\sin 90° + 2\cos 90° = 3$$

Le trou est aux cotes machine $(-2 \,; 3)$, à la même distance de l'origine : $\sqrt{9 + 4} = \sqrt{13}$ dans les deux repères.

![Le repère machine et le repère pièce tourné de 90° ; le trou se lit (3 ; 2) sur les axes de la pièce et (−2 ; 3) sur ceux de la machine](img/cb-graphe-ex.svg)

**Sur le graphe.** En suivant les axes de la pièce (orange), on avance de 3 sur $x$ pièce (qui pointe vers le haut) puis de 2 sur $y$ pièce (qui pointe vers la gauche). On arrive au trou, que les axes de la machine lisent en $(-2 \,; 3)$.

# Pièges classiques

> **Piège classique** : se tromper de sens. $z' = z\,e^{i\theta}$ passe de la base de la pièce (tournée de $+\theta$) à la base de la machine. Pour l'autre sens, on multiplie par $e^{-i\theta}$ ; multiplier encore par $e^{i\theta}$ doublerait l'angle. Test rapide : avec $\theta = 90°$, le point $(1 \,; 0)$ de la pièce doit donner $\vec{e}_1\,' = (0 \,; 1)$ dans la machine.

> **Piège n°2** : confondre degrés et radians. Dans $e^{i\theta}$, l'angle s'écrit en radians ($30° = \pi/6$), et une calculatrice réglée en radians donne $\cos 30 \approx 0{,}154$, pas $\cos 30° \approx 0{,}866$.

> **Piège n°3** : oublier l'origine. Si l'origine de la pièce n'est pas celle de la machine, il faut aussi **ajouter le décalage** : $z' = z\,e^{i\theta} + z_O$. Et dans l'autre sens, on retire d'abord le décalage, puis on tourne : $z = (z' - z_O)\,e^{-i\theta}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Puissances : allonger et tourner

1. Mettre $z = 1 + i\sqrt{3}$ sous forme exponentielle.
2. En déduire $z^4$ sous forme exponentielle, puis algébrique.
3. Interpréter géométriquement le passage de $z$ à $z^4$.

**Solution**

1. **Module et argument.**

   $$r = \sqrt{1 + 3} = 2 \qquad \cos\theta = \frac{1}{2},\ \sin\theta = \frac{\sqrt{3}}{2} \quad \Rightarrow \quad \theta = \frac{\pi}{3}$$

   $$z = 2\,e^{i\pi/3}$$

2. **Puissance 4.** Les modules se multiplient, les arguments s'additionnent :

   $$z^4 = 2^4\,e^{i\,4\pi/3} = 16\left(-\frac{1}{2} - i\,\frac{\sqrt{3}}{2}\right) = -8 - 8\sqrt{3}\,i \approx -8 - 13{,}86\,i$$

3. **Interprétation.** À chaque multiplication par $z$, la flèche est allongée de 2 et tournée de 60° : après quatre, elle est 16 fois plus longue et tournée de 240°.

![Les points z, z², z³, z⁴ en spirale : modules 2, 4, 8, 16 et angles 60°, 120°, 180°, 240°](img/cb-graphe-ex1.svg)

**Sur le graphe.** Les quatre flèches forment une spirale : chacune est deux fois plus longue que la précédente et tournée de 60° de plus. $z^3 = 8\,e^{i\pi} = -8$ tombe sur l'axe réel négatif, $z^4 = (-8 \,; -13{,}86)$ sous l'axe.

## Exercice 2 — Enchaîner deux rotations

Une pince de robot tourne de 45°, puis de $-75°$. Un point de la pince est en $z = 5\,e^{i\,20°}$. Où arrive-t-il ? Quelle rotation unique donne le même résultat ?

**Solution**

Deux multiplications successives ; les arguments s'additionnent :

$$z'' = z \cdot e^{i\,45°} \cdot e^{-i\,75°} = 5\,e^{i\,(20° + 45° - 75°)} = 5\,e^{-i\,10°}$$

Le point reste à 5 de l'axe et arrive à l'angle $-10°$, soit $(4{,}924 \,; -0{,}868)$. Une seule rotation de $45° - 75° = -30°$ donne le même résultat.

![Le cercle de rayon 5 : le point à 20°, puis à 65° après +45°, puis à −10° après −75° ; la flèche unique de −30° relie directement 20° à −10°](img/cb-graphe-ex2.svg)

**Sur le graphe.** Le point monte d'abord jusqu'à 65° (arc orange), puis redescend jusqu'à $-10°$ (arc vert). L'arc violet, de $-30°$, va directement du départ à l'arrivée : c'est la rotation équivalente.

## Exercice 3 — Pièce posée de travers sur la table (exercice pivot : programmation FAO)

**Énoncé.** Une pièce est bridée sur la table, tournée de $\theta = 30°$, avec son origine au point machine $z_O = 120 + 80\,i$ (cotes en mm). Un perçage est coté $(10 \,; 4{,}6)$ sur le dessin de la pièce. La tolérance de position est de $\pm 0{,}1$ mm.

![La table de la machine, la pièce bridée tournée de 30° avec son origine en (120 ; 80), son repère x, y, et le perçage coté (10 ; 4,6) dans la pièce](img/cb-piece.svg)

1. Calculer les cotes machine du perçage.
2. Un programmeur oublie la rotation et programme $z_O + z$. Quelle erreur de position commet-il ?
3. Le palpeur mesure un autre trou en $(140 \,; 100)$ machine. Quelles sont ses cotes dans le repère pièce ?

**Solution**

1. **Rotation, puis décalage d'origine.** Avec $e^{i\pi/6} \approx 0{,}866 + 0{,}5\,i$ :

   $$z\,e^{i\theta} = (10 + 4{,}6\,i)(0{,}866 + 0{,}5\,i)$$

   $$x = 10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 6{,}36 \qquad y = 10 \times 0{,}5 + 4{,}6 \times 0{,}866 = 8{,}98$$

   $$z' = (6{,}36 + 120) + (8{,}98 + 80)\,i = 126{,}36 + 88{,}98\,i$$

2. **Sans la rotation.** Le programmeur obtient $130 + 84{,}6\,i$. L'écart :

   $$\sqrt{(130 - 126{,}36)^2 + (84{,}6 - 88{,}98)^2} = \sqrt{3{,}64^2 + 4{,}38^2} \approx 5{,}7 \text{ mm}$$

   C'est 57 fois la tolérance.

3. **Dans l'autre sens : retirer l'origine, puis tourner de $-30°$.**

   $$z = (140 + 100\,i - 120 - 80\,i)\,e^{-i\pi/6} = (20 + 20\,i)(0{,}866 - 0{,}5\,i)$$

   $$z = (17{,}32 + 10) + (17{,}32 - 10)\,i = 27{,}32 + 7{,}32\,i$$

   Le trou palpé est en $(27{,}32 \,; 7{,}32)$ dans le repère pièce : on peut le comparer directement à la cote du dessin.

```python run
import cmath, math
rot = cmath.exp(1j * math.radians(30))
zO, z = 120 + 80j, 10 + 4.6j
bon = z * rot + zO
print(f"cotes machine : ({bon.real:.2f} ; {bon.imag:.2f})")
print(f"erreur sans rotation : {abs((z + zO) - bon):.2f} mm")
palpe = 140 + 100j
piece = (palpe - zO) / rot
print(f"trou palpé, repère pièce : ({piece.real:.2f} ; {piece.imag:.2f})")
```

![Vue de dessus exacte : l'origine pièce en (120 ; 80), les axes de la pièce à 30°, le perçage en (126,36 ; 88,98) ; le point faux (130 ; 84,6) à 5,7 mm ; le trou palpé (140 ; 100), lu (27,32 ; 7,32) dans la pièce](img/cb-graphe-ex3.svg)

**Sur le graphe.** Les axes de la pièce (orange) partent de $(120 \,; 80)$ avec une pente de 30°. Le bon perçage (vert) est sur le chemin « 10 sur $x$ pièce, puis 4,6 sur $y$ pièce ». Le point faux (rouge), calculé sans rotation, est décalé de 5,7 mm. Le trou palpé (violet) se lit 27,32 sur $x$ pièce et 7,32 sur $y$ pièce.

**Décision : on programme les cotes machine avec la rotation et le décalage d'origine, $z' = z\,e^{i\theta} + z_O$ (perçage en 126,36 ; 88,98) ; oublier la rotation coûte 5,7 mm, 57 fois la tolérance, et les palpages se relisent dans le repère pièce par $z = (z' - z_O)\,e^{-i\theta}$.**

# Ce qu'il faut retenir

- Une base = deux flèches ; changer de base, c'est tourner la boussole, pas le point.
- Multiplier par $i$, c'est tourner de 90° ; par $e^{i\theta}$, de $\theta$ :
  - $\boldsymbol{e^{i\theta} = \cos\theta + i\sin\theta}$
  - $\boldsymbol{z' = z\,e^{i\theta}}$ (pièce vers machine)
  - $\boldsymbol{z = z'\,e^{-i\theta}}$ (machine vers pièce)
- Les arguments s'additionnent, les modules se multiplient :
  - $\boldsymbol{r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\,e^{i(\theta_1 + \theta_2)}}$
- Avec un décalage d'origine : $\boldsymbol{z' = z\,e^{i\theta} + z_O}$.
- Image mentale : la même flèche lue avec deux boussoles.
- En GMP : pièce posée de travers, palpage, robotique, torseurs.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer de la pièce à la machine | $z' = z\,e^{i\theta}$ (+ $z_O$) | Les formules |
| Passer de la machine à la pièce | $z = (z' - z_O)\,e^{-i\theta}$ | Exercice 3 |
| Tourner de 90° | multiplier par $i$ | Exemple travaillé |
| Mettre en forme exponentielle | $r = \lvert z \rvert$, $\theta$ par $\cos$ et $\sin$ | Exercice 1 |
| Enchaîner des rotations | additionner les arguments | Exercice 2 |
| Écrire le même calcul en matrice | $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$ | Le lien dans le fil rouge |

# Ressources et liens

- [YouTube — forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=forme+exponentielle+nombre+complexe+terminale)
- [YouTube — rotation et nombres complexes](https://www.youtube.com/results?search_query=rotation+nombres+complexes+terminale)
- [YouTube — changement de repère en mécanique](https://www.youtube.com/results?search_query=changement+de+rep%C3%A8re+m%C3%A9canique+rotation)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
