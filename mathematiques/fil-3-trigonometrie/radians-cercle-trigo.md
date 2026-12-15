---
id: Timmy-MAT-TRI-RCER-001
titre: Radians et cercle trigonométrique : faire tourner l'angle
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, radians, cercle trigonométrique, cosinus et sinus d'un réel, vitesse angulaire, vitesse de coupe]
ordre: 2
resume: L'angle devient une longueur d'arc (le radian) et le triangle devient un point qui tourne sur un cercle de rayon 1 ; le cosinus et le sinus sont alors définis pour tout nombre réel. À l'atelier, c'est la vitesse de coupe v = r·ω et la position des trous sur un cercle de perçage.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [trigonométrie du triangle rectangle](trigonometrie-triangle.md) · **Sert à** : [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT), vitesse de coupe en usinage

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · trigonométrie : cercle trigonométrique, longueur d'arc, radian, enroulement de la droite sur le cercle, cosinus et sinus d'un nombre réel, valeurs remarquables

# Ce que la notion représente

## Le triangle s'arrête à 90°

<!-- zone-niveau triangle-limite-90 : 3ème → Première -->
::: niveau 3ème
Dans un triangle rectangle, les deux angles aigus mesurent entre 0° et 90° : le cosinus et le sinus ne sont définis que pour ces angles. Or à l'atelier, presque tout **tourne** : une broche, une fraise, une poulie. Un point d'une fraise fait des tours complets, 50 fois par seconde.

Il faut donc des angles de 120°, de 270°, de plusieurs tours.

L'idée : on prend un triangle rectangle dont l'hypoténuse mesure 1, et on fait **tourner** cette hypoténuse autour d'un point fixe. Son extrémité dessine un cercle de rayon 1, parcouru dans le sens contraire des aiguilles d'une montre. En Première, ce cercle s'appelle le **cercle trigonométrique**.
:::

::: niveau Seconde
Le cosinus et le sinus d'un angle aigu se lisent dans un triangle rectangle : l'angle reste entre 0° et 90°. Or à l'atelier, presque tout **tourne** : une broche, une fraise, une poulie, un plateau diviseur. Un point d'une fraise fait des tours complets, 50 fois par seconde.

Il faut donc des angles de 120°, de 270°, de plusieurs tours.

On place un triangle rectangle d'hypoténuse 1 dans un repère orthonormé, un sommet à l'origine $O$, et on fait **tourner** l'hypoténuse autour de $O$. Son extrémité décrit le cercle de centre $O$ et de rayon 1, parcouru dans le sens contraire des aiguilles d'une montre : le **cercle trigonométrique** de Première.
:::

::: niveau Première
Dans un triangle rectangle, les angles aigus restent entre 0° et 90°. Or à l'atelier, presque tout **tourne** : une broche, une fraise, une poulie, un plateau diviseur. Un point d'une fraise fait des tours complets, 50 fois par seconde.

Il faut donc des angles de 120°, de 270°, de plusieurs tours, et des cosinus et sinus qui gardent un sens pour ces angles.

L'idée est de garder le triangle d'hypoténuse 1 du cours précédent, mais de faire **tourner** son hypoténuse autour d'un point fixe. Son extrémité décrit un cercle de rayon 1. Muni d'un sens de parcours, le sens inverse des aiguilles d'une montre appelé **sens direct**, ce cercle est le **cercle trigonométrique**.
:::

::: facile
À l'atelier, beaucoup de pièces **tournent**.
Il faut des angles plus grands que 90°.
On prend un cercle de rayon 1.
Un point tourne sur ce cercle.
Il tourne dans le **sens direct** : le sens contraire des aiguilles d'une montre.
Ce cercle s'appelle le **cercle trigonométrique**.
:::

## Mesurer un angle par une longueur d'arc

<!-- zone-niveau angle-longueur-arc : 3ème → Première -->
::: niveau 3ème
Le degré est une convention : on a découpé le tour en 360 parts. On peut aussi mesurer un angle par **la longueur de l'arc** qu'il découpe sur un cercle de rayon $r$. Cette longueur est proportionnelle à l'angle ; on la divise par le rayon :

$$\theta = \frac{\ell}{r}$$

Si l'arc a la même longueur que le rayon, l'angle mesure environ 57,3° : c'est **1 radian**, l'unité vue en Première. Le tour complet a pour longueur le périmètre $2\pi r$ : il mesure donc $2\pi$ radians, soit 360°.
:::

::: niveau Seconde
Le degré est une convention : on a découpé le tour en 360 parts. Sur un cercle de rayon $r$, la longueur $\ell$ de l'arc découpé par un angle est proportionnelle à cet angle. On mesure l'angle en comparant cette longueur au rayon :

$$\theta = \frac{\ell}{r}$$

Un arc de même longueur que le rayon donne un angle d'environ 57,3° : c'est **1 radian**, unité étudiée en Première. Le tour complet, de longueur $2\pi r$, mesure $2\pi$ radians. Quotient de deux longueurs, une mesure en radians est un nombre sans unité.
:::

::: niveau Première
Le degré est une convention : on a découpé le tour en 360 parts. Il existe une mesure plus naturelle. On regarde **la longueur de l'arc** que l'angle découpe sur le cercle, et on la compare au rayon :

$$\theta = \frac{\ell}{r}$$

Si l'arc a la même longueur que le rayon, l'angle vaut **1 radian** (environ 57,3°). Le tour complet a pour longueur $2\pi r$ : il mesure donc $2\pi$ radians. Le radian n'a pas d'unité, puisque c'est le quotient de deux longueurs.
:::

![1. Sur un cercle de rayon r, un arc de longueur r découpe un angle de 1 radian, environ 57,3°. 2. Sur le cercle de rayon 1, les angles courants en radians : π/6, π/4, π/3, π/2, π et 3π/2](img/radians-arc.svg)

::: facile
Un angle coupe un morceau du cercle.
Ce morceau s'appelle un **arc**.
On mesure l'angle avec la longueur de l'arc.
Cette mesure est le **radian**.
Un arc de la longueur du rayon donne 1 radian.
1 radian fait environ 57 degrés.
Le tour complet fait $2\pi$ radians.
:::

## Un point qui tourne : cosinus et sinus deviennent ses coordonnées

<!-- zone-niveau point-image-cos-sin : 3ème → Première -->
::: niveau 3ème
Dans un repère, on trace le cercle de centre $O$ et de rayon 1. Le point $M$ part de $I(1\,;\,0)$ et tourne sur ce cercle. Pour un angle aigu, $OM = 1$ est l'hypoténuse d'un triangle rectangle : le cosinus vaut côté adjacent sur 1, c'est l'**abscisse** de $M$ ; le sinus vaut côté opposé sur 1, c'est l'**ordonnée** de $M$.

Au-delà de 90°, $M$ passe à gauche de l'axe vertical. À 120°, l'angle entre $OM$ et l'axe horizontal vaut $180° - 120° = 60°$. Or $\cos 60° = 0{,}5$ et $\sin 60° \approx 0{,}87$ : $M$ a pour abscisse $-0{,}5$ et pour ordonnée environ 0,87. En Première, ces coordonnées deviennent le cosinus et le sinus de 120°.
:::

::: niveau Seconde
Dans un repère orthonormé, le point $M$ part de $I(1\,;\,0)$ et tourne sur le cercle de centre $O$ et de rayon 1. Pour un angle aigu, le triangle rectangle d'hypoténuse $OM = 1$ donne : abscisse de $M$ = cosinus de l'angle, ordonnée de $M$ = sinus de l'angle.

En Première, on **définit** le cosinus et le sinus par ces coordonnées, pour tout angle. Au-delà de 90°, $M$ passe à gauche de l'axe vertical : son abscisse devient **négative**. À 120°, l'angle avec l'axe horizontal vaut 60° ; avec $\cos 60° = 0{,}5$ et $\sin 60° \approx 0{,}87$, on trouve $M(-0{,}5\,;\,0{,}87)$ environ.
:::

::: niveau Première
On enroule la droite des réels autour du cercle trigonométrique, en partant du point $I(1\,;\,0)$ : les réels positifs dans le sens direct, les réels négatifs dans l'autre sens. Le programme appelle cette construction l'**enroulement de la droite sur le cercle trigonométrique**.

Chaque réel $\theta$ vient se poser sur un point $M$ du cercle, l'**image du réel** $\theta$ ; la longueur de l'arc de $I$ à $M$ vaut $|\theta|$. On **définit** alors :

- le **cosinus** du réel $\theta$, noté $\cos\theta$, est l'**abscisse** de $M$ (son ombre sur l'axe horizontal) ;
- le **sinus** du réel $\theta$, noté $\sin\theta$, est l'**ordonnée** de $M$ (son ombre sur l'axe vertical).

Pour un angle aigu, on retrouve exactement le cosinus et le sinus du triangle rectangle d'hypoténuse 1 du cours précédent. Mais la définition vaut pour tout réel. Au-delà de 90°, le point passe à gauche de l'axe vertical : son abscisse, donc le cosinus, devient **négative**. Par exemple, à 120°, soit $\frac{2\pi}{3}$ rad, $\cos\theta = -0{,}5$ et $\sin\theta \approx 0{,}87$.
:::

![Le cercle trigonométrique : le point M à l'angle 2π/3 (120°) a pour abscisse cos = −0,5 et pour ordonnée sin ≈ 0,87 ; les signes de cos et sin dans chaque quart du cercle](img/radians-cercle.svg)

::: facile
Le point M est sur le cercle.
Le **cosinus** est la place de M sur l'axe horizontal.
Le **sinus** est la place de M sur l'axe vertical.
Après 90°, le point passe à gauche.
Alors le cosinus devient **négatif**.
:::

## Ouverture : quand le point tourne sans arrêt, cosinus et sinus deviendront des fonctions en Terminale

Ce prolongement est étudié en Terminale (programme de spécialité de terminale générale, BO spécial n° 8 du 25 juillet 2019, « Fonctions sinus et cosinus ») ; il n'est pas au programme de Première et sert seulement à voir où mène le cercle trigonométrique.

Si on fait tourner $M$ à vitesse constante et qu'on trace son ordonnée en fonction de l'angle, on obtient une **vague** qui se répète à chaque tour : la courbe de la **fonction sinus**, $x \mapsto \sin x$. L'abscisse donne la même vague, décalée d'un quart de tour : la courbe de la **fonction cosinus**.

Ces deux fonctions sont **périodiques de période** $2\pi$ : pour tout réel $x$, $\cos(x + 2\pi) = \cos x$ et $\sin(x + 2\pi) = \sin x$. C'est le langage de tout ce qui tourne et de tout ce qui vibre.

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

> **À retenir** : en radians, **un angle est une longueur d'arc** sur le cercle trigonométrique. Le cosinus et le sinus d'un réel $\theta$ sont **l'abscisse et l'ordonnée de son point image** sur ce cercle.

::: facile
Le point M tourne sans arrêt.
On dessine sa hauteur pour chaque angle.
On obtient une **vague**.
Cette vague est la courbe de la **fonction sinus**.
La vague recommence à chaque tour, tous les $2\pi$.
On dit que la fonction est **périodique**.
:::

# Les formules

## Degrés et radians

Un demi-tour mesure 180° et aussi $\pi$ rad (la moitié de $2\pi$). D'où la règle de conversion :

$$\pi \text{ rad} = 180°$$

$$\theta_{\text{rad}} = \theta_{\text{deg}} \times \frac{\pi}{180}$$

Pour 90°, on trouve

$$90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1{,}571\text{ rad}$$

Pour 1 rad,

$$\frac{180}{\pi} \approx 57{,}3°$$

**Ce que cela représente.**

- **Données.** Un cercle de rayon $r$ et un arc de longueur $\ell$.
- **Méthode.** L'angle en radians compte **combien de rayons** on peut poser le long de l'arc : $\theta = \ell / r$.
- **Résultat.** Arc de longueur $r$ : $\theta = 1$ rad (dessin du début, panneau 1) ; demi-tour : $\theta = \pi \approx 3{,}14$ ; tour complet : $\theta = 2\pi \approx 6{,}28$.
- **Interprétation.** Le radian mesure l'angle par une longueur, sans unité de degré.

## Longueur d'arc

En retournant la définition $\theta = \frac{\ell}{r}$, on obtient la longueur de l'arc :

$$\ell = r\,\theta \qquad (\theta \text{ en radians})$$

C'est la formule qui justifie le radian : en degrés, il faudrait écrire $\ell = r\,\theta \times \frac{\pi}{180}$.

## Vitesse angulaire et vitesse périphérique

Une broche tourne à $N$ tours par minute. Un tour vaut $2\pi$ rad et une minute 60 s, d'où la **vitesse angulaire** en radians par seconde :

$$\omega = \frac{2\pi N}{60}$$

Pendant une durée $t$, la broche tourne de l'angle $\theta = \omega t$, et un point situé au rayon $r$ parcourt l'arc $\ell = r\,\omega t$. Sa vitesse, la **vitesse périphérique**, vaut donc :

$$v = r\,\omega$$

**Ce que cela représente.**

- **Données.** Une fraise de rayon 10 mm à 3000 tr/min, soit $\omega = 3000 \times 2\pi / 60 \approx 314{,}2$ rad/s, pendant $t = 1$ ms.
- **Méthode.** Tous les points tournent du même angle $\theta = \omega t$ ; l'arc parcouru vaut $\ell = r\,\theta$.
- **Résultat.** $\theta = 314{,}2 \times 0{,}001 \approx 0{,}314$ rad (18°) ; périphérie : $\ell = 10 \times 0{,}314 \approx 3{,}14$ mm ; mi-rayon : $\ell = 5 \times 0{,}314 \approx 1{,}57$ mm (dessin).
- **Interprétation.** La vitesse de coupe dépend du diamètre de l'outil, et elle est nulle au centre.

![Une fraise de rayon 10 mm qui tourne à 3000 tr/min : en 1 ms, elle tourne de 0,314 rad (18°) ; le point A de la périphérie parcourt un arc de 3,14 mm, le point B à 5 mm du centre un arc de 1,57 mm ; leurs vitesses sont tangentes au cercle](img/radians-vitesse.svg)

## La relation fondamentale et les angles associés

Le point $M(\cos\theta\,;\,\sin\theta)$ est à la distance 1 du centre $O$. D'après le théorème de Pythagore, pour **tout** réel $\theta$ :

$$\cos^2\theta + \sin^2\theta = 1$$

Les symétries du cercle relient le réel $\theta$ à ses **angles associés** $-\theta$, $\pi - \theta$ et $\pi + \theta$ :

$$\cos(-\theta) = \cos\theta \qquad \sin(-\theta) = -\sin\theta$$

$$\cos(\pi - \theta) = -\cos\theta \qquad \sin(\pi - \theta) = \sin\theta$$

$$\cos(\pi + \theta) = -\cos\theta \qquad \sin(\pi + \theta) = -\sin\theta$$

**Ce que cela représente.**

- **Données.** Le point à $\dfrac{\pi}{6}$, de coordonnées $\left(\dfrac{\sqrt{3}}{2} \,;\, \dfrac{1}{2}\right) \approx (0{,}87 \,;\, 0{,}5)$.
- **Méthode.** On prend ses reflets (dessin) : dans l'axe horizontal, $\theta \to -\theta$ ; dans l'axe vertical, $\theta \to \pi - \theta$ ; par le centre, $\theta \to \pi + \theta$.
- **Résultat.** À $-\dfrac{\pi}{6}$ : $\approx (0{,}87 \,;\, -0{,}5)$ ; à $\pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$ : $\approx (-0{,}87 \,;\, 0{,}5)$ ; à $\pi + \dfrac{\pi}{6} = \dfrac{7\pi}{6}$ : $\approx (-0{,}87 \,;\, -0{,}5)$.
- **Interprétation.** Il suffit de connaître les angles de 0 à $\dfrac{\pi}{2}$. En Terminale, la première ligne dira que la fonction cosinus est **paire** et la fonction sinus **impaire**.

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

La suite du fil fait tourner ce point de plus en plus vite :

- **[Formules d'addition](formules-addition.md).** Elles disent ce qui se passe quand on enchaîne deux rotations.
- **[Nombres complexes](nombres-complexes.md).** Ils écrivent le point tournant en un seul nombre, $e^{i\theta}$.
- **[Transmissions et vibrations](transmissions-engrenages-vibrations.md).** Elles l'appliquent aux engrenages et aux machines qui vibrent.

À l'atelier, la formule $v = r\,\omega$ sert tous les jours pour régler une vitesse de coupe.

# Exemple travaillé

**Vitesse de coupe d'une fraise.** Une broche tourne à 3000 tr/min et porte une fraise de diamètre 20 mm. Quelle est la vitesse de coupe, c'est-à-dire la vitesse d'une dent à la périphérie ?

**Étape 1, passer en radians par seconde.** Chaque tour vaut $2\pi$ rad, chaque minute 60 s :

$$\omega = \frac{2\pi \times 3000}{60} = 100\pi \approx 314{,}2 \text{ rad/s}$$

**Étape 2, appliquer $v = r\,\omega$.** Le rayon vaut 10 mm, soit 0,010 m :

$$v = 0{,}010 \times 100\pi = \pi \approx 3{,}14 \text{ m/s}$$

**Étape 3, passer en m/min**, l'unité des catalogues d'outils :

$$\pi \times 60 \approx 3{,}1416 \times 60 \approx 188{,}5 \text{ m/min}$$

**Étape 4, vérifier** avec la formule d'atelier $V_c = \frac{\pi D N}{1000}$ ($D$ en mm, $N$ en tr/min, $V_c$ en m/min) :

$$V_c = \frac{\pi \times 20 \times 3000}{1000} \approx 188{,}5 \text{ m/min} \;✓$$

Les deux formules sont la même : $\pi D N / 1000$ revient à $r\,\omega$ écrit avec les unités de l'atelier.

```python run
from math import pi

SECONDS_PER_MINUTE = 60
MM_PER_M = 1000
MS_PER_S = 1000

spindle_speed_rpm = 3000  # fréquence de rotation N, en tr/min
tool_diameter_mm = 20     # diamètre D de la fraise, en mm

angular_speed = 2 * pi * spindle_speed_rpm / SECONDS_PER_MINUTE  # rad/s
tool_radius_m = tool_diameter_mm / 2 / MM_PER_M
cutting_speed = tool_radius_m * angular_speed  # m/s
cutting_speed_per_minute = cutting_speed * SECONDS_PER_MINUTE  # m/min
turn_duration_ms = SECONDS_PER_MINUTE / spindle_speed_rpm * MS_PER_S

print(f"omega = {angular_speed:.1f} rad/s")
print(f"v = {cutting_speed:.2f} m/s = {cutting_speed_per_minute:.1f} m/min")
print(f"un tour dure {turn_duration_ms:.0f} ms")
```

![1. La vitesse v = r ω en fonction du rayon, de 0 à 10 mm, pour ω = 314,2 rad/s : une droite qui part de 0 et atteint 3,14 m/s au rayon 10 mm, 1,57 m/s à 5 mm. 2. L'angle parcouru θ = ω t en fonction du temps : 2π rad, soit un tour, en 20 ms](img/radians-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La vitesse $v = r\,\omega$ est **proportionnelle** au rayon : $v = 0{,}010 \times 314{,}2 \approx 3{,}14$ m/s à la périphérie, $\approx 1{,}57$ m/s à mi-rayon, $0$ au centre.
- **Panneau 2.** L'angle $\theta = \omega t$ augmente d'environ 314,2 rad par seconde ; il atteint $2\pi \approx 6{,}28$ rad, un tour complet, au bout de :

  $$t = \frac{2\pi}{100\pi} = 0{,}02 \text{ s} = 20 \text{ ms}$$

- **Interprétation.** 50 tours par seconde, soit 3000 tr/min. Une fraise à bout hémisphérique coupe mal en son centre, où $v = 0$.

**Étape 5, interpréter.** Pour l'acier avec une fraise en carbure, les catalogues conseillent couramment 150 à 250 m/min : environ 188,5 m/min est dans la plage. Avec une fraise deux fois plus grosse à la même fréquence, la vitesse de coupe doublerait ; c'est pour cela que les grosses fraises tournent moins vite.

# Pièges classiques

> **Piège classique** : oublier le mode de la calculatrice. En mode radians, $\cos(30)$ ne donne pas $\cos 30° \approx 0{,}866$ mais $\cos(30 \text{ rad}) \approx 0{,}154$. Avant tout calcul, vérifiez le mode (DEG ou RAD). Contrôle rapide : $\cos(60)$ doit donner 0,5 en degrés.

> **Piège n°2** : confondre tr/min et rad/s. Écrire $\omega = 3000$ rad/s pour une broche à 3000 tr/min est faux : il faut multiplier par $2\pi$ et diviser par 60, ce qui donne environ 314 rad/s, presque 10 fois moins. La formule $v = r\,\omega$ ne marche **qu'avec** $\omega$ en rad/s.

> **Piège n°3** : appliquer $\cos^2 + \sin^2 = 1$ à deux angles différents. $\cos^2 30° + \sin^2 60° = 0{,}75 + 0{,}75 = 1{,}5$, pas 1. La relation vient d'**un seul** point du cercle : elle n'est vraie que pour le même réel.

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

::: demonstration

**Données.** $\pi$ rad $= 180°$ ; un tour $= 2\pi$ rad.

**On cherche.** 90° en radians, $\frac{5\pi}{6}$ rad en degrés, 0,75 tour en radians.

**Raisonnement.** Démonstration directe : la proportionnalité entre degrés et radians donne les trois conversions.

**Étape 1, 90° en radians.** Les mesures en degrés et en radians sont proportionnelles, de coefficient $\frac{\pi}{180}$ :

$$\theta = 90 \times \frac{\pi}{180}$$

On simplifie la fraction par 90 :

$$\theta = \frac{\pi}{2} \approx 1{,}571 \text{ rad}$$

**Étape 2, $\frac{5\pi}{6}$ rad en degrés.** On remplace $\pi$ rad par 180° :

$$\frac{5\pi}{6} \text{ rad} = \frac{5 \times 180}{6} \text{ degrés}$$

On calcule $5 \times 180 = 900$, puis $900 \div 6 = 150$ :

$$\frac{5\pi}{6} \text{ rad} = 150°$$

**Étape 3, 0,75 tour en radians.**

$$\theta = 0{,}75 \times 2\pi$$

On calcule $0{,}75 \times 2 = 1{,}5$ :

$$\theta = 1{,}5\pi \approx 4{,}712 \text{ rad}$$

**Conclusion.** $90° = \frac{\pi}{2}$ rad, $\frac{5\pi}{6}$ rad $= 150°$ et 0,75 tour $= \frac{3\pi}{2}$ rad $\approx 4{,}712$ rad.

:::

```python run
from math import pi, radians, degrees

print(f"90° = {radians(90):.3f} rad (π/2 = {pi / 2:.3f})")
print(f"5π/6 rad = {degrees(5 * pi / 6):.0f}°")
print(f"0,75 tour = {0.75 * 2 * pi:.3f} rad")
```

![1. Les trois angles sur le cercle : 90° = π/2, 150° = 5π/6, 270° = 3π/2. 2. La droite de conversion θ en rad = θ en degrés × π/180, de 0 à 360° : 1,571 rad à 90°, 2,618 rad à 150°, 4,712 rad à 270°](img/radians-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** La conversion $\theta_{\text{rad}} = \theta_{\text{deg}} \times \pi / 180$ passe par l'origine, de coefficient directeur :

  $$\frac{\pi}{180} \approx 0{,}0175$$

- **Lectures.** $90° \to 1{,}571$ rad ; $150° \to 2{,}618$ rad ; $270° \to 4{,}712$ rad ; $360° \to 2\pi \approx 6{,}28$ rad.
- **Interprétation.** Convertir des degrés en radians est une proportionnalité.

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
   | 1 | $\pi/3$ | 20 | ≈ 34,64 |
   | 2 | $2\pi/3$ | −20 | ≈ 34,64 |
   | 3 | $\pi$ | −40 | 0 |
   | 4 | $4\pi/3$ | −20 | ≈ −34,64 |
   | 5 | $5\pi/3$ | 20 | ≈ −34,64 |

   Vérification pour le trou 1 : $20^2 + 34{,}64^2 \approx 400 + 1200 = 1600 = 40^2$ ✓.

::: demonstration

**Données.** 6 trous régulièrement répartis ; cercle de perçage de diamètre 80 mm, donc de rayon $R = 40$ mm, centré à l'origine ; trou 0 sur l'axe X.

**On cherche.** L'angle entre deux trous voisins et les coordonnées des six trous.

**Raisonnement.** Démonstration directe : le partage du tour donne l'angle, le cosinus et le sinus donnent les coordonnées.

**Étape 1, l'angle.** Le tour complet, $2\pi$ rad, est partagé en 6 angles égaux :

$$\frac{2\pi}{6} = \frac{\pi}{3} \text{ rad} = 60°$$

**Étape 2, le point image sur le cercle trigonométrique.** Le trou $k$ est l'image du réel $k\frac{\pi}{3}$. Sur le cercle de rayon 1, ses coordonnées sont $\left(\cos k\frac{\pi}{3}\,;\,\sin k\frac{\pi}{3}\right)$. Le cercle de perçage est 40 fois plus grand, donc :

$$X_k = 40\cos\left(k\frac{\pi}{3}\right) \qquad Y_k = 40\sin\left(k\frac{\pi}{3}\right)$$

**Étape 3, le trou 1.** Avec les valeurs remarquables $\cos\frac{\pi}{3} = \frac{1}{2}$ et $\sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$ :

$$X_1 = 40 \times \frac{1}{2} = 20 \text{ mm}$$

De même pour l'ordonnée, avec le sinus :

$$Y_1 = 40 \times \frac{\sqrt{3}}{2} = 20\sqrt{3} \approx 34{,}64 \text{ mm}$$

**Étape 4, les autres trous par les angles associés.** $\frac{2\pi}{3} = \pi - \frac{\pi}{3}$, donc $\cos\frac{2\pi}{3} = -\cos\frac{\pi}{3}$ et $\sin\frac{2\pi}{3} = \sin\frac{\pi}{3}$ : le trou 2 est en $(-20\,;\,34{,}64)$. De même, $\frac{4\pi}{3} = \pi + \frac{\pi}{3}$ donne $(-20\,;\,-34{,}64)$ et $\frac{5\pi}{3} = 2\pi - \frac{\pi}{3}$ donne $(20\,;\,-34{,}64)$. Les trous 0 et 3 sont en $(40\,;\,0)$ et $(-40\,;\,0)$.

**Conclusion.** Deux trous voisins sont séparés de $\frac{\pi}{3}$ rad (60°) ; les coordonnées sont celles du tableau, avec $Y = \pm 20\sqrt{3} \approx \pm 34{,}64$ mm.

:::

```python run
from math import cos, sin, pi

R = 40  # rayon du cercle de perçage, en mm
for k in range(6):
    angle = k * pi / 3
    print(f"trou {k} : X = {R * cos(angle):6.2f} mm ; "
          f"Y = {R * sin(angle):6.2f} mm")
```

![Le cercle de perçage de rayon 40 mm et ses six trous espacés de 60°, avec leurs coordonnées : (40 ; 0), (20 ; 34,64), (−20 ; 34,64), (−40 ; 0), (−20 ; −34,64), (20 ; −34,64)](img/radians-graphe-ex2.svg)

**Sur le graphe.**

- **Placement.** Les six trous suivent $X_k = 40\cos(k\pi/3)$ et $Y_k = 40\sin(k\pi/3)$, pour $k = 0, \ldots, 5$.
- **Signes de $X$.** Les trous 2, 3 et 4, à gauche de l'axe vertical, ont $X_k < 0$ (cosinus négatif).
- **Signes de $Y$.** Les trous 4 et 5, sous l'axe horizontal, ont $Y_k < 0$.
- **Interprétation.** Par symétrie, il suffisait de calculer **un seul** trou, le trou 1 : les autres ont les mêmes nombres, au signe près.

## Exercice 3 — Transmission par poulies (exercice pivot : usinage)

**Énoncé.** Un moteur tourne à 1450 tr/min. Sa poulie, de diamètre 80 mm, entraîne par courroie la poulie de la broche, de diamètre 200 mm. La courroie ne glisse pas : elle a la même vitesse sur les deux poulies.

La broche porte une fraise de diamètre 63 mm ; le fabricant conseille une vitesse de coupe de 100 à 140 m/min.

![1. Le moteur à 1450 tr/min et sa poulie de 80 mm, la courroie à 6,07 m/s, la poulie de broche de 200 mm qui tourne à 580 tr/min. 2. La chaîne du calcul : N moteur, ω moteur, vitesse de courroie, ω broche, N broche](img/radians-poulies.svg)

1. Calculer la vitesse angulaire du moteur, en rad/s.
2. Calculer la vitesse de la courroie.
3. En déduire la fréquence de rotation de la broche, et le rapport $\frac{N_{\text{broche}}}{N_{\text{moteur}}}$.
4. La vitesse de coupe convient-elle ? Quels diamètres de fraise conviendraient avec cette broche ?

**Solution**

1. **Vitesse angulaire du moteur.**

   Application numérique, avec $N_m = 1450$ tr/min :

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

::: demonstration

**Données.** $N_m = 1450$ tr/min ; poulie motrice $D_1 = 80$ mm ; poulie de broche $D_2 = 200$ mm ; courroie sans glissement ; fraise $D = 63$ mm ; vitesse de coupe conseillée de 100 à 140 m/min.

**On cherche.** $\omega_m$, la vitesse $v$ de la courroie, la fréquence $N_b$ de la broche, puis la vitesse de coupe $V_c$.

**Raisonnement.** Démonstration directe : de la vitesse angulaire du moteur à la vitesse de coupe, par la vitesse commune de la courroie.

**Étape 1, vitesse angulaire du moteur.** Un tour vaut $2\pi$ rad et une minute 60 s :

$$\omega_m = \frac{2\pi N_m}{60}$$

Application numérique, avec $N_m = 1450$ tr/min :

$$\omega_m = \frac{2\pi \times 1450}{60} \approx 151{,}8 \text{ rad/s}$$

**Étape 2, vitesse de la courroie.** Elle est égale à la vitesse périphérique de la poulie motrice, de rayon $r_1 = 0{,}040$ m :

$$v = r_1\,\omega_m$$

Application numérique :

$$v \approx 0{,}040 \times 151{,}8 \approx 6{,}07 \text{ m/s}$$

**Étape 3, vitesse de la broche.** Sans glissement, la poulie de broche, de rayon $r_2 = 0{,}100$ m, a la même vitesse périphérique :

$$\omega_b = \frac{v}{r_2} \approx \frac{6{,}07}{0{,}100} \approx 60{,}7 \text{ rad/s}$$

On repasse en tours par minute : un tour vaut $2\pi$ rad et une minute 60 s.

$$N_b = \frac{60\,\omega_b}{2\pi} \approx 580 \text{ tr/min}$$

**Étape 4, vitesse de coupe.**

$$V_c = \frac{\pi D N_b}{1000}$$

Application numérique, avec $D = 63$ mm et $N_b \approx 580$ tr/min :

$$V_c \approx \frac{\pi \times 63 \times 580}{1000} \approx 114{,}8 \text{ m/min}$$

**Conclusion.** La broche tourne à environ 580 tr/min (rapport $0{,}4$) et la fraise de 63 mm coupe à environ 114,8 m/min, dans la plage conseillée ; les fraises d'environ 54,9 à 76,8 mm conviennent.

:::

```python run
from math import pi

SECONDS_PER_MINUTE = 60
MM_PER_M = 1000

motor_speed_rpm = 1450       # N_m, en tr/min
motor_pulley_mm = 80         # diamètre D1 de la poulie motrice
spindle_pulley_mm = 200      # diamètre D2 de la poulie de broche
tool_diameter_mm = 63        # diamètre D de la fraise
min_cutting_speed = 100      # m/min, conseillé par le fabricant
max_cutting_speed = 140      # m/min

motor_angular_speed = 2 * pi * motor_speed_rpm / SECONDS_PER_MINUTE
belt_speed = motor_pulley_mm / 2 / MM_PER_M * motor_angular_speed
spindle_angular_speed = belt_speed / (spindle_pulley_mm / 2 / MM_PER_M)
spindle_speed_rpm = SECONDS_PER_MINUTE * spindle_angular_speed / (2 * pi)
speed_ratio = spindle_speed_rpm / motor_speed_rpm
cutting_speed = pi * tool_diameter_mm * spindle_speed_rpm / MM_PER_M
min_diameter = min_cutting_speed * MM_PER_M / (pi * spindle_speed_rpm)
max_diameter = max_cutting_speed * MM_PER_M / (pi * spindle_speed_rpm)

print(f"ω moteur = {motor_angular_speed:.1f} rad/s ; "
      f"courroie = {belt_speed:.2f} m/s")
print(f"broche : {spindle_speed_rpm:.0f} tr/min "
      f"(rapport {speed_ratio:.2f}) ; Vc = {cutting_speed:.1f} m/min")
print(f"diamètres possibles : {min_diameter:.1f} à {max_diameter:.1f} mm")
```

![La vitesse de coupe Vc = π D × 580 / 1000 en fonction du diamètre D de la fraise, de 0 à 100 mm ; la bande conseillée de 100 à 140 m/min ; la fraise de 63 mm donne 114,8 m/min ; les diamètres de 54,9 à 76,8 mm restent dans la bande](img/radians-graphe-ex3.svg)

**Sur le graphe.**

- **Droite.** À $N = 580$ tr/min fixé, $V_c = \pi D N / 1000$ est **proportionnelle** au diamètre.
- **Bande verte.** La plage conseillée, $100 \leq V_c \leq 140$ m/min.
- **Lecture.** La fraise de 63 mm donne $V_c = \pi \times 63 \times 580 / 1000 \approx 114{,}8$ m/min, dans la bande.
- **Bornes.** La droite entre dans la bande à $D \approx 54{,}9$ mm et en sort à $D \approx 76{,}8$ mm.
- **Interprétation.** En dehors de ces diamètres, il faudrait changer de poulies.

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

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Cercle trigonométrique : tout le cours en vidéo](https://youtu.be/wJjb3CSS3cg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer des degrés aux radians et réciproquement](https://youtu.be/-fu9bSBKM00)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Lire une valeur sur le cercle trigonométrique](https://youtu.be/NGZKQf9eLyg)
- [YouTube — radians et cercle trigonométrique, cours et exemples](https://www.youtube.com/results?search_query=radians+cercle+trigonom%C3%A9trique+premi%C3%A8re)
- [YouTube — vitesse de coupe et fréquence de rotation en usinage](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+usinage)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
