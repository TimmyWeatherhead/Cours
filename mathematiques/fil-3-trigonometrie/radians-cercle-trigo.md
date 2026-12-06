---
titre: Radians et cercle trigonométrique : faire tourner l'angle
niveau: intermediaire
classe: Première
tags: [premiere, radians, cercle trigonométrique, fonctions cos et sin, vitesse angulaire, vitesse de coupe]
ordre: 2
resume: L'angle devient une longueur d'arc (le radian) et le triangle devient un point qui tourne sur un cercle de rayon 1 ; cos et sin deviennent des fonctions définies pour tout angle. À l'atelier, c'est la vitesse de coupe v = r·ω et la position des trous sur un cercle de perçage.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [trigonométrie du triangle rectangle](trigonometrie-triangle.md) · **Sert à** : [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT), vitesse de coupe en usinage

# Ce que la notion représente

## Le triangle s'arrête à 90°

Dans un triangle rectangle, les angles aigus restent entre 0° et 90°. Or à l'atelier, presque tout **tourne** : une broche, une fraise, une poulie, un plateau diviseur. Un point d'une fraise fait des tours complets, 50 fois par seconde. Il faut donc des angles de 120°, de 270°, de plusieurs tours, et des cosinus et sinus qui gardent un sens pour ces angles.

L'idée est de garder le triangle d'hypoténuse 1 du cours précédent, mais de faire **tourner** son hypoténuse autour d'un point fixe. Son extrémité décrit un cercle de rayon 1 : c'est le **cercle trigonométrique**.

## Mesurer un angle par une longueur d'arc

Le degré est une convention : on a découpé le tour en 360 parts. Il existe une mesure plus naturelle. On regarde **la longueur de l'arc** que l'angle découpe sur le cercle, et on la compare au rayon :

$$\theta = \frac{\ell}{r}$$

Si l'arc a la même longueur que le rayon, l'angle vaut **1 radian** (environ 57,3°). Le tour complet a pour longueur $2\pi r$ : il mesure donc $2\pi$ radians. Le radian n'a pas d'unité, puisque c'est le quotient de deux longueurs.

![1. Sur un cercle de rayon r, un arc de longueur r découpe un angle de 1 radian, environ 57,3°. 2. Sur le cercle de rayon 1, les angles courants en radians : π/6, π/4, π/3, π/2, π et 3π/2](img/radians-arc.svg)

## Un point qui tourne : cos et sin deviennent ses coordonnées

On place un point $M$ sur le cercle de rayon 1, à l'angle $\theta$ compté depuis l'axe horizontal, dans le sens inverse des aiguilles d'une montre. On **définit** alors :

- $\cos\theta$ = l'**abscisse** de $M$ (son ombre sur l'axe horizontal) ;
- $\sin\theta$ = l'**ordonnée** de $M$ (son ombre sur l'axe vertical).

Pour un angle aigu, c'est exactement le triangle d'hypoténuse 1 du cours précédent. Mais la définition marche pour tout angle. Au-delà de 90°, le point passe à gauche de l'axe vertical : son abscisse, donc le cosinus, devient **négative**. Par exemple, à 120°, soit $\frac{2\pi}{3}$ rad, $\cos\theta = -0{,}5$ et $\sin\theta \approx 0{,}87$.

![Le cercle trigonométrique : le point M à l'angle 2π/3 (120°) a pour abscisse cos = −0,5 et pour ordonnée sin ≈ 0,87 ; les signes de cos et sin dans chaque quart du cercle](img/radians-cercle.svg)

## Quand le point tourne sans arrêt, cos et sin deviennent des courbes

Si on fait tourner $M$ à vitesse constante et qu'on trace son ordonnée en fonction de l'angle, on obtient une **vague** qui se répète à chaque tour : la courbe de $\sin$. L'abscisse donne la même vague, décalée d'un quart de tour : la courbe de $\cos$. Ce sont des fonctions **périodiques**, de période $2\pi$ : c'est le langage de tout ce qui tourne et de tout ce qui vibre.

![1. Le point M à l'angle π/3 sur le cercle de rayon 1. 2. Les courbes de sin θ et cos θ pour θ de 0 à 2π : en π/3, sin ≈ 0,87 et cos = 0,5 ; la hauteur du point se reporte sur la courbe de sin](img/radians-fonctions.svg)

```mermaid
flowchart TB
    C["Cercle de rayon 1"] --> M["Point M<br/>à l'angle θ"]
    M --> X["cos θ<br/>= abscisse"]
    M --> Y["sin θ<br/>= ordonnée"]
    A["Angle en radians<br/>= arc / rayon"] --> M
    X --> F["Fonctions<br/>périodiques"]
    Y --> F
    A --> V["v = r ω<br/>vitesse de coupe"]
```

> **À retenir** : en radians, **un angle est une longueur d'arc** sur le cercle de rayon 1. Et sur ce cercle, le cosinus et le sinus sont simplement **les coordonnées du point qui tourne**.

# Les formules

## Degrés et radians

Un demi-tour mesure 180° et aussi $\pi$ rad (la moitié de $2\pi$). D'où la règle de conversion :

$$\pi \text{ rad} = 180°$$

$$\theta_{\text{rad}} = \theta_{\text{deg}} \times \frac{\pi}{180}$$

Pour 90°, on trouve

$$90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1{,}571\text{ rad}$$

Pour 1 rad,

$$\frac{180}{\pi} \approx 57{,}3°$$

**Ce que cela représente.** Un angle en radians compte **combien de rayons** on peut poser le long de l'arc. Sur le dessin du début (panneau 1), l'arc de 1 rad a exactement la longueur du rayon. Le demi-tour en contient $\pi \approx 3{,}14$, le tour complet $2\pi \approx 6{,}28$.

## Longueur d'arc

En retournant la définition $\theta = \frac{\ell}{r}$, on obtient la longueur de l'arc :

$$\ell = r\,\theta \qquad (\theta \text{ en radians})$$

C'est la formule qui justifie le radian : en degrés, il faudrait écrire $\ell = r\,\theta \times \frac{\pi}{180}$.

## Vitesse angulaire et vitesse périphérique

Une broche tourne à $N$ tours par minute. Un tour vaut $2\pi$ rad et une minute 60 s, d'où la **vitesse angulaire** en radians par seconde :

$$\omega = \frac{2\pi N}{60}$$

Pendant une durée $t$, la broche tourne de l'angle $\theta = \omega t$, et un point situé au rayon $r$ parcourt l'arc $\ell = r\,\omega t$. Sa vitesse, la **vitesse périphérique**, vaut donc :

$$v = r\,\omega$$

**Ce que cela représente.** Tous les points de l'outil tournent du **même angle** dans le même temps, mais ceux qui sont loin du centre parcourent un **arc plus long**. Pour une fraise de rayon 10 mm à 3000 tr/min, en une milliseconde, l'outil tourne de 0,314 rad (18°) : le point de la périphérie parcourt 3,14 mm, le point à mi-rayon seulement 1,57 mm (dessin). C'est pourquoi la vitesse de coupe dépend du diamètre de l'outil, et pourquoi elle est nulle au centre.

![Une fraise de rayon 10 mm qui tourne à 3000 tr/min : en 1 ms, elle tourne de 0,314 rad (18°) ; le point A de la périphérie parcourt un arc de 3,14 mm, le point B à 5 mm du centre un arc de 1,57 mm ; leurs vitesses sont tangentes au cercle](img/radians-vitesse.svg)

## L'équation du cercle et les symétries

Le point $M(\cos\theta ; \sin\theta)$ est à la distance 1 du centre. Pythagore donne, pour **tout** angle :

$$\cos^2\theta + \sin^2\theta = 1$$

Les symétries du cercle donnent des relations entre angles :

$$\cos(-\theta) = \cos\theta \qquad \sin(-\theta) = -\sin\theta$$

$$\cos(\pi - \theta) = -\cos\theta \qquad \sin(\pi - \theta) = \sin\theta$$

$$\cos(\pi + \theta) = -\cos\theta \qquad \sin(\pi + \theta) = -\sin\theta$$

**Ce que cela représente.** On part du point à $\frac{\pi}{6}$, de coordonnées $(0{,}87 ; 0{,}5)$. Son reflet dans l'axe horizontal est le point à $-\frac{\pi}{6}$ : même abscisse, ordonnée opposée. Son reflet dans l'axe vertical est le point à $\pi - \frac{\pi}{6} = \frac{5\pi}{6}$ : abscisse opposée, même ordonnée. Le point diamétralement opposé, à $\pi + \frac{\pi}{6}$, a les deux coordonnées opposées (dessin). Il suffit donc de connaître les angles de 0 à $\frac{\pi}{2}$ : les autres s'en déduisent par symétrie.

![Le point à π/6 (0,87 ; 0,5) et ses trois reflets : à −π/6 (0,87 ; −0,5), à 5π/6 (−0,87 ; 0,5), à 7π/6 (−0,87 ; −0,5)](img/radians-symetries.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\theta$ (rad) | angle = arc / rayon | position angulaire d'un plateau diviseur |
| $N$ (tr/min) | fréquence de rotation | 3000 tr/min sur une broche |
| $\omega$ (rad/s) | vitesse angulaire | $\omega = 100\pi \approx 314$ rad/s |
| $v = r\,\omega$ | vitesse périphérique | vitesse de coupe d'une fraise, vitesse d'une courroie |
| $\cos\theta$, $\sin\theta$ | coordonnées du point sur le cercle de rayon 1 | position d'un trou sur un cercle de perçage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Triangle rectangle<br/>cos, sin, tan"] --> N["Radians et<br/>cercle trigo"]
    N --> A["Formules<br/>d'addition"]
    A --> C["Complexes<br/>eⁱᶿ"]
    C --> T["Transmissions,<br/>vibrations (BUT)"]
    N --> U["Vitesse de coupe<br/>v = r ω"]
```

Le [triangle rectangle](trigonometrie-triangle.md) donnait le cosinus et le sinus comme des **rapports** de côtés, pour des angles de 0° à 90°. Ce cours les transforme en **coordonnées** d'un point qui tourne, valables pour tout angle, et remplace le degré par le radian, qui relie directement l'angle à la longueur parcourue.

La suite du fil fait tourner ce point de plus en plus vite. Les [formules d'addition](formules-addition.md) disent ce qui se passe quand on enchaîne deux rotations ; les [nombres complexes](nombres-complexes.md) écrivent le point tournant en un seul nombre, $e^{i\theta}$ ; les [transmissions et vibrations](transmissions-engrenages-vibrations.md) l'appliquent aux engrenages et aux machines qui vibrent. À l'atelier, la formule $v = r\,\omega$ sert tous les jours pour régler une vitesse de coupe.

# Exemple travaillé

**Vitesse de coupe d'une fraise.** Une broche tourne à 3000 tr/min et porte une fraise de diamètre 20 mm. Quelle est la vitesse de coupe, c'est-à-dire la vitesse d'une dent à la périphérie ?

**Étape 1, passer en radians par seconde.** Chaque tour vaut $2\pi$ rad, chaque minute 60 s :

$$\omega = \frac{2\pi \times 3000}{60} = 100\pi \approx 314{,}2 \text{ rad/s}$$

**Étape 2, appliquer $v = r\,\omega$.** Le rayon vaut 10 mm, soit 0,010 m :

$$v = 0{,}010 \times 314{,}2 \approx 3{,}14 \text{ m/s}$$

**Étape 3, passer en m/min**, l'unité des catalogues d'outils :

$$3{,}14 \times 60 \approx 188{,}5 \text{ m/min}$$

**Étape 4, vérifier** avec la formule d'atelier $V_c = \frac{\pi D N}{1000}$ ($D$ en mm, $N$ en tr/min, $V_c$ en m/min) :

$$V_c = \frac{\pi \times 20 \times 3000}{1000} \approx 188{,}5 \text{ m/min} \;✓$$

Les deux formules sont la même : $\pi D N / 1000$ revient à $r\,\omega$ écrit avec les unités de l'atelier.

```python run
import math
N = 3000          # tr/min
D = 20            # mm
omega = 2 * math.pi * N / 60
v = (D / 2 / 1000) * omega          # m/s
print(f"omega = {omega:.1f} rad/s")
print(f"v = {v:.2f} m/s = {v*60:.1f} m/min")
print(f"un tour dure {60/N*1000:.0f} ms")
```

![1. La vitesse v = r ω en fonction du rayon, de 0 à 10 mm, pour ω = 314,2 rad/s : une droite qui part de 0 et atteint 3,14 m/s au rayon 10 mm, 1,57 m/s à 5 mm. 2. L'angle parcouru θ = ω t en fonction du temps : 2π rad, soit un tour, en 20 ms](img/radians-graphe-ex.svg)

**Sur le graphe.** Panneau 1 : la vitesse est **proportionnelle** au rayon. On lit 3,14 m/s à la périphérie, deux fois moins (1,57 m/s) à mi-rayon, et 0 au centre. C'est pourquoi une fraise à bout hémisphérique coupe mal en son centre. Panneau 2 : l'angle parcouru augmente à vitesse constante, 314,2 rad par seconde. Il atteint $2\pi \approx 6{,}28$ rad, un tour complet, au bout de :

$$t = \frac{2\pi}{100\pi} = 0{,}02 \text{ s} = 20 \text{ ms}$$

ce qui fait bien 50 tours par seconde, soit 3000 tr/min.

**Étape 5, interpréter.** Pour l'acier avec une fraise en carbure, les catalogues conseillent couramment 150 à 250 m/min : 188 m/min est dans la plage. Avec une fraise deux fois plus grosse à la même fréquence, la vitesse de coupe doublerait ; c'est pour cela que les grosses fraises tournent moins vite.

# Pièges classiques

> **Piège classique** : oublier le mode de la calculatrice. En mode radians, $\cos(30)$ ne donne pas $\cos 30° \approx 0{,}866$ mais $\cos(30 \text{ rad}) \approx 0{,}154$. Avant tout calcul, vérifier le mode (DEG ou RAD). Contrôle rapide : $\cos(60)$ doit donner 0,5 en degrés.

> **Piège n°2** : confondre tr/min et rad/s. Écrire $\omega = 3000$ rad/s pour une broche à 3000 tr/min est faux : il faut multiplier par $2\pi$ et diviser par 60, ce qui donne 314 rad/s, presque 10 fois moins. La formule $v = r\,\omega$ ne marche **qu'avec** $\omega$ en rad/s.

> **Piège n°3** : appliquer $\cos^2 + \sin^2 = 1$ à deux angles différents. $\cos^2 30° + \sin^2 60° = 0{,}75 + 0{,}75 = 1{,}5$, pas 1. L'identité vient d'**un seul** point du cercle : elle n'est vraie que pour le même angle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Conversions d'angles

1. Convertir 90° en radians.
2. Convertir $\frac{5\pi}{6}$ rad en degrés.
3. Convertir 0,75 tour en radians.

**Solution**

1. **Degrés vers radians.** On multiplie par $\frac{\pi}{180}$ :

   $$90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1{,}571 \text{ rad}$$

2. **Radians vers degrés.** On remplace $\pi$ par 180° :

   $$\frac{5\pi}{6} = \frac{5 \times 180°}{6} = 150°$$

3. **Tours vers radians.** Un tour vaut $2\pi$ rad :

   $$0{,}75 \times 2\pi = 1{,}5\pi \approx 4{,}712 \text{ rad}$$

   Vérification : 0,75 tour = 270°, et $270 \times \frac{\pi}{180} = 1{,}5\pi$ ✓.

![1. Les trois angles sur le cercle : 90° = π/2, 150° = 5π/6, 270° = 3π/2. 2. La droite de conversion θ en rad = θ en degrés × π/180, de 0 à 360° : 1,571 rad à 90°, 2,618 rad à 150°, 4,712 rad à 270°](img/radians-graphe-ex1.svg)

**Sur le graphe.** La conversion est une **droite** passant par l'origine, de pente

$$\frac{\pi}{180} \approx 0{,}0175$$

c'est une proportionnalité. On y lit 1,571 rad pour 90°, 2,618 rad pour 150° et 4,712 rad pour 270°, et $2\pi \approx 6{,}28$ rad au bout, pour 360°.

## Exercice 2 — Percer six trous sur un cercle

Une bride porte 6 trous régulièrement répartis sur un cercle de perçage de diamètre 80 mm, centré sur l'origine de la machine. Le premier trou est sur l'axe X.

1. Quel angle sépare deux trous voisins ?
2. Calculer les coordonnées $(X ; Y)$ des six trous à programmer.

**Solution**

1. **Angle entre deux trous.** Le tour complet est partagé en 6 :

   $$\frac{2\pi}{6} = \frac{\pi}{3} \text{ rad} = 60°$$

2. **Coordonnées.** Le trou numéro $k$ (de 0 à 5) est à l'angle $k\frac{\pi}{3}$, sur un cercle de rayon 40 mm. Sur le cercle de rayon 1, ses coordonnées seraient $(\cos ; \sin)$ ; on les multiplie par 40 :

   $$X_k = 40\cos\left(k\frac{\pi}{3}\right) \qquad Y_k = 40\sin\left(k\frac{\pi}{3}\right)$$

   Avec

   $$\cos\frac{\pi}{3} = 0{,}5$$

   et

   $$\sin\frac{\pi}{3} \approx 0{,}866$$

   donc $40 \times 0{,}866 \approx 34{,}64$ :

   | Trou | Angle | $X$ (mm) | $Y$ (mm) |
   |---|---|---|---|
   | 0 | 0 | 40 | 0 |
   | 1 | $\pi/3$ | 20 | 34,64 |
   | 2 | $2\pi/3$ | −20 | 34,64 |
   | 3 | $\pi$ | −40 | 0 |
   | 4 | $4\pi/3$ | −20 | −34,64 |
   | 5 | $5\pi/3$ | 20 | −34,64 |

   Vérification pour le trou 1 : $20^2 + 34{,}64^2 \approx 400 + 1200 = 1600 = 40^2$ ✓.

![Le cercle de perçage de rayon 40 mm et ses six trous espacés de 60°, avec leurs coordonnées : (40 ; 0), (20 ; 34,64), (−20 ; 34,64), (−40 ; 0), (−20 ; −34,64), (20 ; −34,64)](img/radians-graphe-ex2.svg)

**Sur le graphe.** Les six trous sont placés à partir des formules $X_k = 40\cos(k\pi/3)$ et $Y_k = 40\sin(k\pi/3)$. On retrouve les signes du cercle trigonométrique : les trous 2, 3 et 4, à gauche de l'axe vertical, ont un $X$ négatif (cosinus négatif) ; les trous 4 et 5, sous l'axe horizontal, ont un $Y$ négatif. Les symétries font qu'il suffisait de calculer **un seul** trou, le trou 1 : les autres ont les mêmes nombres, au signe près.

## Exercice 3 — Transmission par poulies (exercice pivot : usinage)

**Énoncé.** Un moteur tourne à 1450 tr/min. Sa poulie, de diamètre 80 mm, entraîne par courroie la poulie de la broche, de diamètre 200 mm. La courroie ne glisse pas : elle a la même vitesse sur les deux poulies. La broche porte une fraise de diamètre 63 mm ; le fabricant conseille une vitesse de coupe de 100 à 140 m/min.

![1. Le moteur à 1450 tr/min et sa poulie de 80 mm, la courroie à 6,07 m/s, la poulie de broche de 200 mm qui tourne à 580 tr/min. 2. La chaîne du calcul : N moteur, ω moteur, vitesse de courroie, ω broche, N broche](img/radians-poulies.svg)

1. Calculer la vitesse angulaire du moteur, en rad/s.
2. Calculer la vitesse de la courroie.
3. En déduire la fréquence de rotation de la broche, et le rapport $\frac{N_{\text{broche}}}{N_{\text{moteur}}}$.
4. La vitesse de coupe convient-elle ? Quels diamètres de fraise conviendraient avec cette broche ?

**Solution**

1. **Vitesse angulaire du moteur.**

   $$\omega_m = \frac{2\pi \times 1450}{60} \approx 151{,}8 \text{ rad/s}$$

2. **Vitesse de la courroie.** C'est la vitesse périphérique de la poulie motrice, de rayon 0,040 m :

   $$v = 0{,}040 \times 151{,}8 \approx 6{,}07 \text{ m/s}$$

3. **Vitesse de la broche.** La poulie de broche a la même vitesse périphérique, à un rayon de 0,100 m :

   $$\omega_b = \frac{6{,}07}{0{,}100} \approx 60{,}7 \text{ rad/s}$$

   $$N_b = \frac{60{,}7 \times 60}{2\pi} \approx 580 \text{ tr/min}$$

   Le rapport vaut :

   $$\frac{580}{1450} = 0{,}4 = \frac{80}{200}$$

   C'est le **rapport de transmission** $r$, égal au rapport des diamètres (motrice sur réceptrice). Son inverse,

   $$\frac{1}{r} = 2{,}5$$

   est le **rapport de réduction** : la grosse poulie divise la vitesse par 2,5 et multiplie le couple d'autant.

4. **Vitesse de coupe.** Avec la formule d'atelier :

   $$V_c = \frac{\pi \times 63 \times 580}{1000} \approx 114{,}8 \text{ m/min}$$

   C'est dans la plage 100 à 140 m/min : **la transmission convient**. Les diamètres possibles vont de

   $$D_{\min} = \frac{100 \times 1000}{\pi \times 580} \approx 54{,}9 \text{ mm}$$

   à

   $$D_{\max} = \frac{140 \times 1000}{\pi \times 580} \approx 76{,}8 \text{ mm}$$

![La vitesse de coupe Vc = π D × 580 / 1000 en fonction du diamètre D de la fraise, de 0 à 100 mm ; la bande conseillée de 100 à 140 m/min ; la fraise de 63 mm donne 114,8 m/min ; les diamètres de 54,9 à 76,8 mm restent dans la bande](img/radians-graphe-ex3.svg)

**Sur le graphe.** À fréquence de rotation fixée (580 tr/min), la vitesse de coupe est **proportionnelle** au diamètre : c'est une droite passant par l'origine. La bande verte est la plage conseillée. La fraise de 63 mm tombe dedans, à 114,8 m/min. La droite entre dans la bande à 54,9 mm et en sort à 76,8 mm : en dehors, il faudrait changer de poulies.

**La vitesse de coupe se règle par la transmission : on part du catalogue d'outils, et on remonte jusqu'aux diamètres des poulies avec v = r ω.**

# Ce qu'il faut retenir

- Un angle en radians est une longueur d'arc sur le cercle de rayon 1 :
  - $\boldsymbol{\theta = \dfrac{\ell}{r}}$
  - $\boldsymbol{\pi \text{ rad} = 180°}$
- Sur le cercle trigonométrique, cos et sin sont les coordonnées du point qui tourne, pour tout angle :
  - $\boldsymbol{\cos^2\theta + \sin^2\theta = 1}$
- Ce qui tourne :
  - $\boldsymbol{\omega = \dfrac{2\pi N}{60}}$
  - $\boldsymbol{v = r\,\omega}$
- Image mentale : le rayon qui balaie le cercle ; cos est son ombre horizontale, sin son ombre verticale.
- En GMP : vitesse de coupe, vitesse de courroie, rapport de transmission, cercles de perçage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir degrés ↔ radians | $\times \frac{\pi}{180}$ ou $\times \frac{180}{\pi}$ | Exercice 1 |
| Convertir tr/min → rad/s | $\omega = \frac{2\pi N}{60}$ | Exemple travaillé |
| Calculer une vitesse de coupe | $v = r\,\omega$ ou $V_c = \frac{\pi D N}{1000}$ | Exemple travaillé, exercice 3 |
| Placer des trous sur un cercle | $X = R\cos\theta$, $Y = R\sin\theta$ | Exercice 2 |
| Calculer un rapport de transmission | $r = \frac{N_{\text{sortie}}}{N_{\text{entrée}}} = \frac{D_{\text{motrice}}}{D_{\text{réceptrice}}}$ | Exercice 3 |
| Déduire un angle d'un autre | symétries du cercle | Les formules |

# Ressources et liens

- [YouTube — radians et cercle trigonométrique, cours et exemples](https://www.youtube.com/results?search_query=radians+cercle+trigonom%C3%A9trique+premi%C3%A8re)
- [YouTube — vitesse de coupe et fréquence de rotation en usinage](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+usinage)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
