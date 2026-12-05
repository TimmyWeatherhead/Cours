---
titre: Changement de base : multiplier par eⁱᶿ, c'est tourner
niveau: intermediaire
tags: [terminale, complexes, rotation, base, trigonométrie, matrices, fao]
ordre: 7
resume: Les bases représentées par des flèches, la rotation comme multiplication par eⁱᶿ, le passage repère pièce ↔ repère machine, et le lien vers la matrice de rotation.
---

> **Fil rouge** : 2 (géométrie & vecteurs) + 3 (trigonométrie) · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) · complexes sous forme exponentielle (Tle maths expertes) · **Sert à** : matrices de rotation → algèbre linéaire, changements de repère, torseurs (BUT GMP)

# Ce que la notion représente : une base, c'est deux flèches

Le plan est décrit par une **base** : deux flèches unitaires $\vec{e_1}$ et $\vec{e_2}$, perpendiculaires. Une base n'est rien d'autre qu'un choix de "boussole" pour lire les coordonnées.

```mermaid
flowchart LR
    subgraph B1["Base (e₁ , e₂) — repère de départ"]
        E1["e₁ = (1 ; 0)<br/>flèche horizontale →"]
        E2["e₂ = (0 ; 1)<br/>flèche verticale ↑"]
    end
    subgraph B2["Base (e₁′ , e₂′) — même plan, tournée de θ"]
        E1P["e₁′ = (cos θ ; sin θ)<br/>flèche tournée de θ"]
        E2P["e₂′ = (−sin θ ; cos θ)<br/>perpendiculaire à e₁′"]
    end
    R["ROTATION d'angle θ<br/>= multiplier par eⁱᶿ"]
    B1 -- "on tourne TOUTE la base" --> R
    R --> B2
```

Changer de base, ce n'est **pas** déformer le plan : c'est faire tourner la boussole. Le point $M$ ne bouge pas ; **ce sont ses coordonnées qui changent** selon la boussole utilisée. Dans la suite, la base 1 est celle de la machine, la base 2 (tournée de $\theta$) celle de la pièce.

```mermaid
flowchart LR
    M["Point M, lu dans la base 2 (tournée) :<br/>z = x + i·y"] -- "× eⁱᶿ" --> M2["Le MÊME point, lu dans la base 1 :<br/>z′ = x′ + i·y′"]
    M2 -- "× e⁻ⁱᶿ" --> M
    N["Le point n'a jamais bougé.<br/>Seule la lecture (la base) a changé."]
```

> **À retenir** : une base = deux flèches. Changer de base = tourner la boussole, pas le point.

# La formule

Multiplier par le complexe $e^{i\theta} = \cos\theta + i\sin\theta$ transforme chaque flèche de la base en la flèche correspondante de la base tournée :

$$\vec{e_1}' = e^{i\theta}\,\vec{e_1} = (\cos\theta + i \sin\theta) \times 1 = \cos\theta + i\sin\theta$$

$$\vec{e_2}' = e^{i\theta}\,\vec{e_2} = (\cos\theta + i \sin\theta) \times i = -\sin\theta + i\cos\theta$$

Et pour **un point** $M$ de coordonnées $(x \,; y)$ dans la base **tournée** : $M = x\,\vec{e_1}' + y\,\vec{e_2}' = x\,e^{i\theta} + y\,i\,e^{i\theta} = (x + iy)\,e^{i\theta}$. Son affixe dans la base de départ est donc :

$$\boxed{\ z' = z \cdot e^{i\theta}\ } \qquad \text{soit} \qquad \begin{cases} x' = x\cos\theta - y\sin\theta \\ y' = x\sin\theta + y\cos\theta \end{cases}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $z = x + iy$ | le point $M$ lu dans la base tournée (pièce) | affixe |
| $e^{i\theta} = \cos\theta + i\sin\theta$ | **l'opérateur de rotation** | multiplier par lui = tourner de $\theta$ |
| $z'$ | le même point, lu dans la base de départ (machine) | |
| $\lvert e^{i\theta} \rvert = 1$ | une rotation n'allonge rien | les distances sont conservées |
| $e^{-i\theta}$ | l'opération inverse | passer de la base de départ à la base tournée : $z = z' \cdot e^{-i\theta}$ |

# Pourquoi ça marche : $i$ est déjà un quart de tour

Le nombre complexe $i$ est, lui-même, une rotation de 90° : $i \times 1 = i$ (la flèche horizontale devient verticale) et $i \times i = -1$ (encore un quart de tour). Multiplier par $e^{i\theta}$ généralise cela à **n'importe quel angle**, et les arguments s'additionnent :

$$e^{i\theta} \cdot e^{i\varphi} = e^{i(\theta + \varphi)} \qquad \text{enchaîner deux rotations = additionner les angles}$$

C'est **le principe fondamental du changement de repère en mécanique** : une pièce a son repère local, la machine a le sien ; la même position physique a deux jeux de coordonnées, reliés par une rotation (et une translation).

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Repères et<br/>vecteurs (2nde)"] --> Q["Cercle trigo et<br/>complexes (Tle)"] --> N["Changement de base<br/>par eⁱᶿ"] --> E1["Matrice de rotation<br/>R(θ) en 2D et 3D"]
    E1 --> E2["Changements de repère<br/>FAO / robotique (BUT)"]
    E1 --> E3["Torseurs (BUT)"]
```

En Terminale, les complexes donnent l'outil de rotation "en une multiplication". En BUT GMP, le même passage s'écrit avec des **matrices** (nécessaires en 3D, où $e^{i\theta}$ ne suffit plus), et sert chaque jour en FAO pour passer du repère pièce au repère machine.

# Exemple travaillé

Le repère pièce est tourné de $\theta = 90°$ par rapport au repère machine. Un trou est programmé à $z = 3 + 2i$ dans le repère pièce.

1. Opérateur de rotation : $e^{i\,90°} = i$.
2. Application :

$$z' = z \cdot i = (3 + 2i)\,i = 3i + 2i^2 = -2 + 3i$$

3. Le trou est aux coordonnées machine $(-2 \,; 3)$.

**Vérification avec les formules réelles :** $x' = 3\cos 90° - 2\sin 90° = -2$ ; $y' = 3\sin 90° + 2\cos 90° = 3$. ✓

# Pièges classiques

> **Piège classique** : se tromper de sens. $z' = z \cdot e^{i\theta}$ passe des coordonnées dans la base tournée de $+\theta$ (sens trigonométrique) aux coordonnées dans la base de départ. Dans l'autre sens, il faut **diviser** : $z = z' \cdot e^{-i\theta}$ ; multiplier encore par $e^{i\theta}$ double l'angle au lieu de l'annuler. Pour vérifier, prendre $\theta = 90°$ et le point $(1 \,; 0)$ de la base tournée : on doit retrouver $\vec{e_1}' = (0 \,; 1)$.

> **Piège n°2** : oublier de convertir les degrés en radians. $e^{i\theta}$ attend un $\theta$ en radians : $\theta = 30°$ s'écrit $\pi/6$ dans les formules, et $\cos 30$ (calculatrice en radians) n'est **pas** $\cos 30°$.

> **Piège n°3** : mélanger les deux lectures. Multiplier par $e^{i\theta}$ peut **tourner un point** (le point bouge, comme la pince du robot de l'exercice 3) ou **changer de base** (le point reste, ses coordonnées changent). Le calcul est le même, mais il faut dire laquelle on fait. Dans les deux cas, la distance à l'origine ne change pas ($|z'| = |z|$) ; si elle change, c'est qu'on a multiplié par un complexe de module $\ne 1$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rotation simple (formes algébrique et exponentielle)

1. Mettre $z = 1 + i\sqrt{3}$ sous forme exponentielle.
2. En déduire $z^4$ sous forme exponentielle, puis algébrique.
3. Interpréter géométriquement : que s'est-il passé entre $z$ et $z^4$ ?

**Solution**

1. $r = \sqrt{1^2 + (\sqrt{3})^2} = 2$ et $\theta = \arctan(\sqrt{3}/1) = \pi/3$, donc $z = 2e^{i\pi/3}$.
2. $z^4 = 2^4\, e^{i\,4\pi/3} = 16\,e^{-i\,2\pi/3}$ (en retranchant $2\pi$). En algébrique : $16\left(\cos(4\pi/3) + i\sin(4\pi/3)\right) = 16\left(-\tfrac{1}{2} - i\tfrac{\sqrt{3}}{2}\right) = -8 - 8i\sqrt{3}$.
3. La flèche a été **allongée d'un facteur $2^4 = 16$** et **tournée de $4 \times 60° = 240°$**. Multiplier par un complexe = allonger (module) et tourner (argument).

## Exercice 2 — Repère pièce ↔ repère machine (exercice pivot)

Sur un centre d'usinage, le repère pièce est tourné de $\theta = 30°$ par rapport au repère machine. Un perçage est programmé à $(10 \,; 4{,}6)$ dans le repère pièce.

1. Écrire la position du perçage sous forme complexe.
2. Calculer ses coordonnées dans le repère machine.
3. Le même calcul, écrit sous forme de matrice, donne quelle opération ? Que devient $e^{i\theta}$ en 3D (troisième axe) ?

**Solution**

1. $z = 10 + 4{,}6i$.
2. $z' = (10 + 4{,}6i)\,e^{i\pi/6}$ avec $e^{i\pi/6} = \frac{\sqrt{3}}{2} + \frac{i}{2} \approx 0{,}866 + 0{,}5i$ :
   $x' = 10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 8{,}66 - 2{,}30 = 6{,}36$ ;
   $y' = 10 \times 0{,}5 + 4{,}6 \times 0{,}866 = 5 + 3{,}98 = 8{,}98$.
   Le perçage est à $(6{,}36 \,; 8{,}98)$ en coordonnées machine.
3. C'est la multiplication par la matrice de rotation :

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \qquad \vec{v}' = R(\theta)\,\vec{v}$$

   Les complexes **sont** la matrice de rotation en 2D, écrite autrement. En 3D, $e^{i\theta}$ ne suffit plus : on utilise une matrice $3 \times 3$ de rotation autour d'un axe et le produit matriciel — objet du module d'algèbre linéaire du BUT.

## Exercice 3 — Enchaînement de deux rotations

Un robot de palettisation tourne sa pince successivement de $45°$ puis de $-75°$. Un point de la pince est à $z = 5e^{i\,20°}$ dans le repère pièce. Où est-il au final (angle et module) ? Quelle seule rotation aurait donné le même résultat ?

**Solution**

Deux multiplications successives :

$$z'' = \left(z \cdot e^{i\,45°}\right) \cdot e^{-i\,75°} = z \cdot e^{i\,(45° - 75°)} = 5\,e^{i\,(20° - 30°)} = 5\,e^{-i\,10°}$$

Le point garde son module 5 et se retrouve à l'angle $-10°$. Une seule rotation de $-30°$ aurait donné le même résultat : **les rotations s'additionnent** car les arguments s'additionnent.

# Ce qu'il faut retenir

- Une base = deux flèches ; changer de base = tourner la boussole, pas le point.
- **Multiplier par $e^{i\theta}$ = tourner de $\theta$** : $z' = z\,e^{i\theta}$ passe de la base tournée à la base de départ, et $e^{-i\theta}$ fait le chemin inverse.
- Module $r$ = longueur de la flèche, argument $\theta$ = son orientation ; multiplier par $r e^{i\theta}$ allonge de $r$ et tourne de $\theta$.
- Enchaîner les rotations = **additionner les arguments** : c'est ce qui rend les complexes (puis les matrices) l'outil naturel des changements de repères en FAO et en robotique.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Placer un point dans une base | coordonnées $(x \,; y)$, affixe $z = x + iy$ | Ce que la notion représente |
| Passer de la base tournée de $\theta$ à la base de départ | $z' = z \cdot e^{i\theta}$ | La formule |
| Passer de la base de départ à la base tournée | $z = z' \cdot e^{-i\theta}$ | Pièges classiques |
| Passer en forme exponentielle | $r = \sqrt{a^2+b^2}$, $\theta = \arctan(b/a)$ si $a > 0$ | Exercice 1 |
| Enchaîner deux rotations | additionner les arguments : $e^{i\theta} \cdot e^{i\varphi} = e^{i(\theta+\varphi)}$ | Exercice 3 |
| Écrire la rotation en 2D matriciel | $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$ | Exercice 2 |
| Passer en 3D | matrice $3 \times 3$ de rotation (algèbre linéaire, BUT) | Le lien dans le fil rouge |

# Ressources et liens

- [Yvan Monka — Forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=yvan+monka+forme+exponentielle+complexe)
- [Yvan Monka — Rotations et complexes](https://www.youtube.com/results?search_query=yvan+monka+rotation+complexe)
- [YouTube — Changement de repère en mécanique / torseurs](https://www.youtube.com/results?search_query=changement+de+rep%C3%A8re+torseur+m%C3%A9canique)
- [YouTube — Matrices de rotation et robotique](https://www.youtube.com/results?search_query=matrice+rotation+robotique+changement+de+base)
- [Khan Academy FR — Nombres complexes](https://fr.khanacademy.org/math/premiere-specialite)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
