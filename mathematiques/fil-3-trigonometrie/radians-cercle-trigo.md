---
id: Timmy-MAT-TRI-RCER-001
titre: Radians et cercle trigonométrique : faire tourner l'angle
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, radians, cercle trigonométrique, cosinus et sinus d'un réel, vitesse angulaire, vitesse de coupe]
metiers: [Programmation machine-outil, Réglage machine, Méthodes]
ordre: 2
resume: Dans un triangle rectangle, un angle aigu s'arrête à 90°. Une roue, elle, fait des tours complets. Ce cours mesure les angles avec une longueur d'arc, le radian, et donne un cosinus et un sinus à tous les angles. Il sert à calculer une vitesse de coupe ou à placer des trous sur un cercle.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [trigonométrie du triangle rectangle](trigonometrie-triangle.md) · **Sert à** : [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT), vitesse de coupe en usinage

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · trigonométrie : cercle trigonométrique, longueur d'arc, radian, enroulement de la droite sur le cercle, cosinus et sinus d'un nombre réel, valeurs remarquables

**À la fin de ce cours, vous saurez :**

- convertir des degrés, des radians et des tours, et calculer une longueur d'arc (exercices 1 et 2) ;
- placer un point sur un cercle avec le cosinus et le sinus (exercice 3) ;
- trouver un sinus à partir d'un cosinus et utiliser les symétries du cercle (exercice 4) ;
- calculer la vitesse d'un point qui tourne (exercices 5 et 6) ;
- suivre un mécanisme qui tourne et trouver l'angle d'une position donnée (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

Un arc de même longueur que le rayon donne un angle d'environ 57,3° : c'est **1 radian**, unité étudiée en Première. Le tour complet, de longueur $2\pi r$, mesure $2\pi$ radians. Quotient de deux longueurs, une mesure en radians est un nombre sans dimension : on écrit « rad » pour la distinguer des degrés.
:::

::: niveau Première
Le degré est une convention : on a découpé le tour en 360 parts. Il existe une mesure plus naturelle. On regarde **la longueur de l'arc** que l'angle découpe sur le cercle, et on la compare au rayon :

$$\theta = \frac{\ell}{r}$$

Si l'arc a la même longueur que le rayon, l'angle vaut **1 radian** (environ 57,3°). Le tour complet a pour longueur $2\pi r$ : il mesure donc $2\pi$ radians. Quotient de deux longueurs, une mesure en radians est un nombre sans dimension ; on écrit « rad » pour rappeler de quelle mesure il s'agit.
:::

![1. Sur un cercle de rayon r, un arc de longueur r découpe un angle de 1 radian, environ 57,3°. 2. Sur le cercle de rayon 1, les angles courants en radians : π/6, π/4, π/3, π/2, π et 3π/2](img/radians-arc.svg)

::: facile
Un angle coupe un morceau du cercle.
Ce morceau s'appelle un **arc**.
On divise la longueur de l'arc par le rayon.
On obtient l'angle en **radians**.
Un arc de la longueur du rayon donne 1 radian.
1 radian fait environ 57 degrés.
Le tour complet fait $2\pi$ radians.
:::

## Un point qui tourne : cosinus et sinus deviennent ses coordonnées

<!-- zone-niveau point-image-cos-sin : 3ème → Première -->
::: niveau 3ème
Dans un repère, on trace le cercle de centre $O$ et de rayon 1. Le point $M$ part de $I(1\,;\,0)$ et tourne sur ce cercle. Pour un angle aigu, $OM = 1$ est l'hypoténuse d'un triangle rectangle. Le cosinus vaut côté adjacent sur 1 : c'est l'**abscisse** de $M$. Le sinus vaut côté opposé sur 1 : c'est l'**ordonnée** de $M$.

Au-delà de 90°, $M$ passe à gauche de l'axe vertical. À 120°, l'angle entre $OM$ et l'axe horizontal vaut $180° - 120° = 60°$. Or $\cos 60° = 0{,}5$ et $\sin 60° \approx 0{,}87$ : $M$ a pour abscisse $-0{,}5$ et pour ordonnée environ 0,87. En Première, ces coordonnées deviennent le cosinus et le sinus de 120°.
:::

::: niveau Seconde
Dans un repère orthonormé, le point $M$ part de $I(1\,;\,0)$ et tourne sur le cercle de centre $O$ et de rayon 1. Pour un angle aigu, le triangle rectangle d'hypoténuse $OM = 1$ donne : abscisse de $M$ = cosinus de l'angle, ordonnée de $M$ = sinus de l'angle.

En Première, on **définit** le cosinus et le sinus par ces coordonnées, pour tout angle. Au-delà de 90°, $M$ passe à gauche de l'axe vertical : son abscisse devient **négative**. À 120°, l'angle avec l'axe horizontal vaut 60° ; avec $\cos 60° = 0{,}5$ et $\sin 60° \approx 0{,}87$, on trouve $M(-0{,}5\,;\,0{,}87)$ environ.
:::

::: niveau Première
On enroule la droite des réels autour du cercle trigonométrique, en partant du point $I(1\,;\,0)$. Les réels positifs vont dans le sens direct, les réels négatifs dans l'autre sens. Le programme appelle cette construction l'**enroulement de la droite sur le cercle trigonométrique**.

Chaque réel $\theta$ vient se poser sur un point $M$ du cercle, l'**image du réel** $\theta$. Le chemin parcouru sur le cercle, de $I$ à $M$, a pour longueur $|\theta|$. On **définit** alors :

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

Ce prolongement est étudié en Terminale (programme de spécialité de terminale générale, BO spécial n° 8 du 25 juillet 2019, « Fonctions sinus et cosinus »). Il n'est pas au programme de Première. Il montre seulement où mène le cercle trigonométrique.

On fait tourner $M$ à vitesse constante et on trace son ordonnée en fonction de l'angle. On obtient une **vague** qui se répète à chaque tour : la courbe de la **fonction sinus**, $x \mapsto \sin x$. L'abscisse donne la même vague, décalée d'un quart de tour : la courbe de la **fonction cosinus**.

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

> **À retenir** :
>
> - **Radian.** Un angle en radians est une **longueur d'arc** sur le cercle de rayon 1.
> - **Cosinus et sinus.** Ce sont **l'abscisse et l'ordonnée** du point image de $\theta$ sur le cercle trigonométrique.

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

Pour passer des degrés aux radians, on multiplie donc par le même nombre :

$$\theta_{\text{rad}} = \theta_{\text{deg}} \times \frac{\pi}{180}$$

- $\theta_{\text{deg}}$ : la mesure de l'angle en degrés ;
- $\theta_{\text{rad}}$ : la mesure du même angle en radians.

Par exemple, un angle de 90° mesure :

$$90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1{,}571\text{ rad}$$

Dans l'autre sens, on multiplie par 180 et on divise par $\pi$. Un angle de 1 rad mesure :

$$\frac{180}{\pi} \approx 57{,}3°$$

**Ce que cela représente.**

- **Données.** Un cercle de rayon $r$ et un arc de longueur $\ell$.
- **Méthode.** L'angle en radians compte **combien de rayons** on peut poser le long de l'arc : $\theta = \ell / r$.
- **Résultat.** Arc de longueur $r$ : $\theta = 1$ rad (dessin du début, panneau 1) ; demi-tour : $\theta = \pi \approx 3{,}14$ ; tour complet : $\theta = 2\pi \approx 6{,}28$.
- **Interprétation.** La mesure ne dépend pas de la taille du cercle : sur un cercle deux fois plus grand, l'arc et le rayon doublent tous les deux.

::: demonstration La règle de conversion des degrés en radians

**Données.** Un angle au centre, mesuré par $\theta_{\text{deg}}$ en degrés et par $\theta_{\text{rad}}$ en radians. Sur le cercle de rayon 1, la mesure en radians est la longueur de l'arc.

**On cherche.** Le lien entre les deux mesures.

**Raisonnement.** Démonstration directe : les deux mesures sont proportionnelles, et le demi-tour donne le coefficient.

**Étape 1, deux mesures proportionnelles.** Mettre deux angles bout à bout ajoute les degrés et ajoute aussi les longueurs d'arc. Un angle deux fois plus grand a donc un arc deux fois plus long : les deux mesures sont proportionnelles.

**Étape 2, le coefficient.**

:::: calcul Le coefficient donné par le demi-tour
- [3] On note $k$ le coefficient de proportionnalité :

  $$\theta_{\text{rad}} = k \times \theta_{\text{deg}}$$

- [4] Le cercle de rayon 1 a pour longueur $2\pi$, donc le demi-tour a un arc de longueur $\pi$ :

  $$\pi = k \times 180$$

- [3] On divise les deux membres par 180 :

  $$k = \frac{\pi}{180}$$

- [1] On remplace $k$ dans la première égalité :

  $$\theta_{\text{rad}} = \theta_{\text{deg}} \times \frac{\pi}{180}$$

::::

**Conclusion.** On passe des degrés aux radians en multipliant par $\pi / 180$, et des radians aux degrés en divisant par ce même nombre.

**Source.** [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay, deuxième partie, angles et polygones réguliers](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf)

:::

## Longueur d'arc

En retournant la définition $\theta = \frac{\ell}{r}$, on obtient la longueur de l'arc :

$$\ell = r\,\theta \qquad (\theta \text{ en radians})$$

- $\ell$ : la longueur de l'arc ;
- $r$ : le rayon du cercle, dans la même unité que $\ell$ ;
- $\theta$ (lettre grecque « thêta ») : l'angle au centre, en radians.

Par exemple, sur un cercle de rayon 30 mm, un angle de 1,5 rad découpe un arc de $30 \times 1{,}5 = 45$ mm.

C'est cette formule qui rend le radian pratique. Avec un angle en degrés, il faudrait encore multiplier par $\pi / 180$.

::: demonstration La longueur d'un arc de rayon r

**Données.** Deux cercles de même centre $O$, de rayons 1 et $r$. Un angle au centre de $\theta$ radians découpe un arc de longueur $\theta$ sur le premier et un arc de longueur $\ell$ sur le second.

**On cherche.** L'expression de $\ell$ avec $r$ et $\theta$.

**Raisonnement.** Démonstration directe : le cercle de rayon $r$ est un agrandissement du cercle de rayon 1.

**Étape unique, l'agrandissement.**

:::: calcul Du cercle de rayon 1 au cercle de rayon r
- [3] L'agrandissement de centre $O$ qui transforme le rayon 1 en $r$ a pour coefficient $r$. Il conserve les angles.
- [4] Un agrandissement multiplie par son coefficient la longueur de tous les segments. Un arc s'approche d'aussi près qu'on veut par une ligne brisée, faite de segments : sa longueur est donc multipliée aussi par $r$.
- [1] L'arc de longueur $\theta$ devient l'arc de longueur :

  $$\ell = r\,\theta$$

::::

**Conclusion.** La longueur de l'arc est le rayon multiplié par l'angle en radians. Elle a la même unité que le rayon : mètre ou millimètre.

**Source.** [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay, deuxième partie, longueur d'un arc de cercle](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf), pour l'arc approché par des lignes brisées.

:::

## Vitesse angulaire et vitesse périphérique

Une broche tourne à $N$ tours par minute. Un tour vaut $2\pi$ rad et une minute 60 s, d'où la **vitesse angulaire** en radians par seconde :

$$\omega = \frac{2\pi N}{60}$$

Pendant une durée $t$, la broche tourne de l'angle $\theta = \omega t$, et un point situé au rayon $r$ parcourt l'arc $\ell = r\,\omega t$. Sa vitesse, la **vitesse périphérique**, vaut donc :

$$v = r\,\omega$$

- $N$ : la **fréquence de rotation**, en tours par minute (tr/min) ;
- $\omega$ (lettre grecque « oméga ») : la vitesse angulaire, en radians par seconde (rad/s) ;
- $r$ : la distance du point à l'axe, en mètres ;
- $v$ : la vitesse du point, en mètres par seconde.

**Ce que cela représente.**

- **Données.** Une fraise de rayon 10 mm à 3000 tr/min, soit $\omega = 3000 \times 2\pi / 60 \approx 314{,}2$ rad/s, pendant $t = 1$ ms.
- **Méthode.** Tous les points tournent du même angle $\theta = \omega t$ ; l'arc parcouru vaut $\ell = r\,\theta$.
- **Résultat.** $\theta = 314{,}2 \times 0{,}001 \approx 0{,}314$ rad (18°) ; périphérie : $\ell = 10 \times 0{,}314 \approx 3{,}14$ mm ; mi-rayon : $\ell = 5 \times 0{,}314 \approx 1{,}57$ mm (dessin).
- **Interprétation.** La vitesse de coupe dépend du diamètre de l'outil, et elle est nulle au centre.

![Une fraise de rayon 10 mm qui tourne à 3000 tr/min : en 1 ms, elle tourne de 0,314 rad (18°) ; le point A de la périphérie parcourt un arc de 3,14 mm, le point B à 5 mm du centre un arc de 1,57 mm ; leurs vitesses sont tangentes au cercle](img/radians-vitesse.svg)

::: demonstration De la fréquence de rotation à la vitesse périphérique

**Données.** Une broche qui tourne régulièrement à $N$ tours par minute ; un point situé à la distance $r$ de l'axe.

**On cherche.** La vitesse angulaire $\omega$, puis la vitesse $v$ du point.

**Raisonnement.** Démonstration directe : une vitesse est une grandeur parcourue divisée par la durée, pour un angle comme pour une longueur.

**Étape 1, la vitesse angulaire.**

:::: calcul L'angle parcouru en une seconde
- [3] En une minute, la broche fait $N$ tours de $2\pi$ rad, donc elle tourne de l'angle $2\pi N$.
- [4] Une minute dure 60 s : on divise l'angle par 60 pour obtenir l'angle parcouru en une seconde.
- [1] La vitesse angulaire, en radians par seconde :

  $$\omega = \frac{2\pi N}{60}$$

::::

**Étape 2, la vitesse du point.**

:::: calcul L'arc parcouru divisé par la durée
- [3] Pendant la durée $t$, l'angle parcouru est $\theta = \omega\,t$. L'arc parcouru vaut donc :

  $$\ell = r\,\omega\,t$$

- [4] La vitesse est la longueur parcourue divisée par la durée :

  $$v = \frac{\ell}{t} = \frac{r\,\omega\,t}{t}$$

- [1] On simplifie par $t$, qui n'est pas nul :

  $$v = r\,\omega$$

::::

**Conclusion.** La vitesse angulaire $\omega$ est en radians par seconde. La vitesse $v = r\,\omega$ est en mètres par seconde si $r$ est en mètres.

**Source.** [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay, deuxième partie, angles et polygones réguliers](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf), pour la mesure d'un angle. Le reste est la définition d'une vitesse.

:::

## La relation fondamentale et les angles associés

Le point $M(\cos\theta\,;\,\sin\theta)$ est à la distance 1 du centre $O$. D'après le théorème de Pythagore, pour **tout** réel $\theta$ :

$$\cos^2\theta + \sin^2\theta = 1$$

Les symétries du cercle relient le réel $\theta$ à ses **angles associés** $-\theta$, $\pi - \theta$ et $\pi + \theta$ :

$$\cos(-\theta) = \cos\theta \qquad \sin(-\theta) = -\sin\theta$$

Pour $\pi - \theta$, seul le cosinus change de signe :

$$\cos(\pi - \theta) = -\cos\theta \qquad \sin(\pi - \theta) = \sin\theta$$

Pour $\pi + \theta$, les deux changent de signe :

$$\cos(\pi + \theta) = -\cos\theta \qquad \sin(\pi + \theta) = -\sin\theta$$

Ici, $\cos^2\theta$ veut dire $(\cos\theta)^2$ : on calcule le cosinus, puis on l'élève au carré.

**Ce que cela représente.**

- **Données.** Le point à $\pi / 6$, de coordonnées $\left(\sqrt{3} / 2 \,;\, 1 / 2\right) \approx (0{,}87 \,;\, 0{,}5)$, démontrées dans la partie suivante.
- **Méthode.** On prend ses reflets (dessin) : dans l'axe horizontal, $\theta \to -\theta$ ; dans l'axe vertical, $\theta \to \pi - \theta$ ; par le centre, $\theta \to \pi + \theta$.
- **Résultat.** À $-\pi / 6$ : $\approx (0{,}87 \,;\, -0{,}5)$ ; à $\pi - \pi / 6 = 5\pi / 6$ : $\approx (-0{,}87 \,;\, 0{,}5)$ ; à $\pi + \pi / 6 = 7\pi / 6$ : $\approx (-0{,}87 \,;\, -0{,}5)$.
- **Interprétation.** Il suffit de connaître les angles de 0 à $\pi / 2$. En Terminale, la première ligne dira que la fonction cosinus est **paire** et la fonction sinus **impaire**.

![Le point à π/6 (0,87 ; 0,5) et ses trois reflets : à −π/6 (0,87 ; −0,5), à 5π/6 (−0,87 ; 0,5), à 7π/6 (−0,87 ; −0,5)](img/radians-symetries.svg)

::: demonstration La relation fondamentale et les trois symétries

**Données.** Le cercle de centre $O$ et de rayon 1 ; le point $M$ image du réel $\theta$, de coordonnées $(x\,;\,y)$ avec $x = \cos\theta$ et $y = \sin\theta$.

**On cherche.** La relation entre $\cos\theta$ et $\sin\theta$, puis les coordonnées des points images de $-\theta$, $\pi - \theta$ et $\pi + \theta$.

**Raisonnement.** Démonstration directe : le théorème de Pythagore dans un repère orthonormé, puis les symétries du cercle.

**Étape 1, la relation fondamentale.**

:::: calcul La distance de O à M
- [3] Dans un repère orthonormé, le théorème de Pythagore donne :

  $$OM^2 = x^2 + y^2$$

- [4] $M$ est sur le cercle de rayon 1, donc $OM = 1$ :

  $$x^2 + y^2 = 1$$

- [1] On remplace $x$ par $\cos\theta$ et $y$ par $\sin\theta$ :

  $$\cos^2\theta + \sin^2\theta = 1$$

::::

**Étape 2, l'image de $-\theta$.** On parcourt le même arc dans l'autre sens. Le point obtenu est le symétrique de $M$ par rapport à l'axe des abscisses, de coordonnées $(x\,;\,-y)$. Le cosinus est conservé, le sinus change de signe.

**Étape 3, l'image de $\pi - \theta$.** On part du point opposé, à l'angle $\pi$, et on recule de $\theta$. Le point obtenu est le symétrique de $M$ par rapport à l'axe des ordonnées, de coordonnées $(-x\,;\,y)$. Le cosinus change de signe, le sinus est conservé.

**Étape 4, l'image de $\pi + \theta$.** Ajouter $\pi$, c'est faire un demi-tour de plus. Le point obtenu est le symétrique de $M$ par rapport à $O$, de coordonnées $(-x\,;\,-y)$. Les deux changent de signe.

**Conclusion.** Pour tout réel, la somme des carrés du cosinus et du sinus vaut 1. Les angles associés ont le même cosinus et le même sinus, au signe près.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositives 8 et 9](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf)

:::

## Les valeurs remarquables

Le cosinus et le sinus de quelques angles sont à connaître par cœur :

| Angle | 0 | $\pi / 6$ (30°) | $\pi / 4$ (45°) | $\pi / 3$ (60°) | $\pi / 2$ (90°) |
|---|---|---|---|---|---|
| Cosinus | 1 | $\sqrt{3} / 2 \approx 0{,}87$ | $\sqrt{2} / 2 \approx 0{,}71$ | $1 / 2$ | 0 |
| Sinus | 0 | $1 / 2$ | $\sqrt{2} / 2 \approx 0{,}71$ | $\sqrt{3} / 2 \approx 0{,}87$ | 1 |

Les deux lignes contiennent les mêmes nombres, dans l'ordre inverse. Avec les symétries, ce tableau donne aussi les angles des trois autres quarts du cercle.

**Ce que cela représente.**

- **Données.** L'angle $3\pi / 4$ (135°), qui n'est pas dans le tableau.
- **Méthode.** On l'écrit avec un angle du tableau : $3\pi / 4 = \pi - \pi / 4$.
- **Résultat.** Le cosinus change de signe, le sinus est conservé :

  $$\cos\frac{3\pi}{4} = -\frac{\sqrt{2}}{2} \qquad \sin\frac{3\pi}{4} = \frac{\sqrt{2}}{2}$$

- **Interprétation.** Le point est à gauche de l'axe vertical et au-dessus de l'axe horizontal, à la même distance des deux axes.

::: demonstration Le cosinus et le sinus de 45°, 60° et 30°

**Données.** Le cercle de centre $O$ et de rayon 1 ; le point $I(1\,;\,0)$ ; le point $M(x\,;\,y)$ image de l'angle étudié, avec $x > 0$ et $y > 0$.

**On cherche.** Les valeurs exactes de $x$ (le cosinus) et de $y$ (le sinus).

**Raisonnement.** Démonstration directe : une figure simple donne une des coordonnées ou une égalité, et la relation $x^2 + y^2 = 1$ donne le reste.

**Étape 1, l'angle de 45°.** La demi-droite $[OM)$ partage l'angle droit des axes en deux angles égaux. $M$ est donc à la même distance des deux axes : $x = y$.

:::: calcul Le cosinus et le sinus de 45°
- [3] On remplace $y$ par $x$ dans $x^2 + y^2 = 1$ :

  $$2x^2 = 1$$

- [4] $x$ est positif, donc on prend la racine carrée positive :

  $$x = \sqrt{\frac{1}{2}} = \frac{1}{\sqrt{2}}$$

- [1] On multiplie le numérateur et le dénominateur par $\sqrt{2}$ :

  $$\cos\frac{\pi}{4} = \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2}$$

::::

**Étape 2, l'angle de 60°.** Le triangle $OIM$ a deux côtés égaux, $OI = OM = 1$, et un angle de 60° entre eux : il est équilatéral. La hauteur issue de $M$ coupe donc $[OI]$ en son milieu, d'où $x = 1 / 2$.

:::: calcul Le sinus de 60°
- [3] On remplace $x$ par sa valeur dans $x^2 + y^2 = 1$ :

  $$y^2 = 1 - \frac{1}{4} = \frac{3}{4}$$

- [4] $y$ est positif, donc on prend la racine carrée positive :

  $$y = \sqrt{\frac{3}{4}} = \frac{\sqrt{3}}{\sqrt{4}}$$

- [1] Comme $\sqrt{4} = 2$ :

  $$\sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$$

::::

**Étape 3, l'angle de 30°.** Le symétrique $M'$ de $M$ par rapport à l'axe des abscisses est à l'angle $-\pi / 6$. Le triangle $OMM'$ a deux côtés de longueur 1 et un angle de 60° entre eux : il est équilatéral, donc $MM' = 1$. Or $MM' = 2y$, d'où $y = 1 / 2$. Le même calcul qu'à l'étape 2 donne $x = \sqrt{3} / 2$.

**Conclusion.** Le tableau est démontré pour 30°, 45° et 60°. Pour 0 et $\pi / 2$, on lit les coordonnées des points $(1\,;\,0)$ et $(0\,;\,1)$. Ce sont des nombres sans unité.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 5](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf), qui utilise un carré et un triangle équilatéral de côté 1.

:::

| Symbole | Signification | Exemple à l'atelier |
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

Le [triangle rectangle](trigonometrie-triangle.md) donnait le cosinus et le sinus comme des **rapports** de côtés, pour des angles de 0° à 90°. Ce cours les transforme en **coordonnées** d'un point qui tourne, valables pour tout angle. Il remplace aussi le degré par le radian, qui relie directement l'angle à la longueur parcourue.

La suite du fil continue avec ce point qui tourne :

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

print(f"ω = {angular_speed:.1f} rad/s".replace(".", ","))
print(f"v = {cutting_speed:.2f} m/s = {cutting_speed_per_minute:.1f} m/min".replace(".", ","))
print(f"un tour dure {turn_duration_ms:.0f} ms".replace(".", ","))
```

![1. La vitesse v = r ω en fonction du rayon, de 0 à 10 mm, pour ω = 314,2 rad/s : une droite qui part de 0 et atteint 3,14 m/s au rayon 10 mm, 1,57 m/s à 5 mm. 2. L'angle parcouru θ = ω t en fonction du temps : 2π rad, soit un tour, en 20 ms](img/radians-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La vitesse $v = r\,\omega$ est **proportionnelle** au rayon : $v = 0{,}010 \times 314{,}2 \approx 3{,}14$ m/s à la périphérie, $\approx 1{,}57$ m/s à mi-rayon, $0$ au centre.
- **Panneau 2.** L'angle $\theta = \omega t$ augmente d'environ 314,2 rad par seconde ; il atteint $2\pi \approx 6{,}28$ rad, un tour complet, au bout de :

  $$t = \frac{2\pi}{100\pi} = 0{,}02 \text{ s} = 20 \text{ ms}$$

- **Interprétation.** 50 tours par seconde, soit 3000 tr/min. Une fraise à bout hémisphérique coupe mal en son centre, où $v = 0$.

**Étape 5, interpréter.** Pour l'acier avec une fraise en carbure, les catalogues conseillent couramment 150 à 250 m/min. Avec environ 188,5 m/min, on est dans la plage. Avec une fraise deux fois plus grosse à la même fréquence, la vitesse de coupe doublerait ; c'est pour cela que les grosses fraises tournent moins vite.

# Pièges classiques

> **Piège classique** : oublier le mode de la calculatrice.
>
> - **Copie fautive.** « $\cos 30° \approx 0{,}154$, d'après ma calculatrice. »
> - **Diagnostic.** La calculatrice était en radians : elle a calculé le cosinus de 30 rad.
> - **Correction.** On passe en mode degrés : $\cos 30° \approx 0{,}866$. Contrôle rapide avant tout calcul : le cosinus de 60° doit donner 0,5.

> **Piège n°2** : confondre tours par minute et radians par seconde.
>
> - **Copie fautive.** « La broche tourne à 3000 tr/min, donc $\omega = 3000$ rad/s. »
> - **Diagnostic.** Un tour vaut $2\pi$ rad et une minute vaut 60 s : il manque les deux conversions.
> - **Correction.** $\omega = 3000 \times 2\pi / 60 \approx 314$ rad/s, presque 10 fois moins. La formule $v = r\,\omega$ ne marche qu'avec $\omega$ en rad/s.

> **Piège n°3** : mélanger deux angles dans $\cos^2\theta + \sin^2\theta = 1$.
>
> - **Copie fautive.** « $\cos^2 30° + \sin^2 60° = 1$, car la somme des carrés vaut toujours 1. »
> - **Diagnostic.** La relation vient d'**un seul** point du cercle : les deux angles doivent être le même.
> - **Correction.** $\cos^2 30° + \sin^2 60° = 0{,}75 + 0{,}75 = 1{,}5$, alors que $\cos^2 30° + \sin^2 30° = 0{,}75 + 0{,}25 = 1$.

> **Piège n°4** : utiliser $\ell = r\,\theta$ avec un angle en degrés.
>
> - **Copie fautive.** « $r = 50$ mm et $\theta = 120°$, donc $\ell = 50 \times 120 = 6\,000$ mm. »
> - **Diagnostic.** 6 m d'arc sur une poulie de 100 mm de diamètre, c'est impossible : le tour complet ne fait que 314 mm.
> - **Correction.** 120° font $2\pi / 3$ rad, donc $\ell = 50 \times 2\pi / 3 \approx 104{,}7$ mm.

> **Piège n°5** : prendre le diamètre pour le rayon.
>
> - **Copie fautive.** « Une fraise de 20 mm tourne à 314 rad/s, donc $v = 0{,}020 \times 314 = 6{,}28$ m/s. »
> - **Diagnostic.** Les plans et les catalogues donnent le diamètre $D$ ; la formule demande le rayon $r = D / 2$.
> - **Correction.** $v = 0{,}010 \times 314 = 3{,}14$ m/s, deux fois moins.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Longueur de courroie au contact d'une poulie

**Difficulté : 1/5**

Une courroie s'enroule sur une poulie de diamètre 100 mm, sur un angle de $\frac{2\pi}{3}$ rad.

1. Convertir cet angle en degrés.
2. Calculer la longueur de courroie en contact avec la poulie, arrondie au dixième de millimètre.

**Solution**

1. **En degrés.** On remplace $\pi$ rad par 180° :

   $$\frac{2\pi}{3} \text{ rad} = \frac{2 \times 180°}{3} = 120°$$

2. **Longueur au contact.** C'est un arc de cercle de rayon $r = 50$ mm. En radians, la longueur d'un arc est le rayon multiplié par l'angle :

   $$\ell = 50 \times \frac{2\pi}{3} = \frac{100\pi}{3} \approx 104{,}7 \text{ mm}$$

::: demonstration

**Données.** Diamètre de la poulie 100 mm, donc rayon $r = 50$ mm ; angle d'enroulement $\theta = \frac{2\pi}{3}$ rad.

**On cherche.** L'angle en degrés, puis la longueur $\ell$ de l'arc de contact.

**Raisonnement.** Démonstration directe : la correspondance $\pi$ rad $= 180°$, puis la définition du radian.

**Étape 1, les formules.** Les mesures en radians et en degrés sont proportionnelles :

$$\theta_{\text{deg}} = \theta \times \frac{180}{\pi}$$

Par définition du radian, un angle de $\theta$ rad intercepte sur un cercle de rayon $r$ un arc de longueur :

$$\ell = r\,\theta$$

**Étape 2, l'angle en degrés.** On remplace $\theta$, puis on simplifie par $\pi$ :

$$\frac{2\pi}{3} \times \frac{180}{\pi} = \frac{2 \times 180}{3} = 120°$$

**Étape 3, la longueur d'arc.** On remplace $r$ et l'angle en radians :

$$50 \times \frac{2\pi}{3} \approx 104{,}7 \text{ mm}$$

**Conclusion.** La courroie s'enroule sur 120° et touche la poulie sur environ 104,7 mm.

:::

```python run
from math import pi, degrees

RADIUS = 50              # mm, half of the 100 mm diameter
WRAP_ANGLE = 2 * pi / 3  # rad


def fr(value):
    return f"{value:.1f}".replace(".", ",")

print(f"angle : {degrees(WRAP_ANGLE):.0f}°")
print(f"longueur au contact : {fr(RADIUS * WRAP_ANGLE)} mm")
```

![Exercice 1 : poulie de diamètre 100 mm (rayon 50 mm), à l'échelle ; la courroie (orange) s'enroule sur un angle de 2π/3 rad, soit 120° ; longueur de courroie au contact 50 × 2π/3 ≈ 104,7 mm](img/radians-courroie.svg)

**Sur le graphe.**

- **Angle.** Les deux rayons en tirets encadrent l'angle d'enroulement, $\frac{2\pi}{3}$ rad, un tiers de tour.
- **Arc orange.** La partie de la courroie posée sur la poulie : 104,7 mm, le tiers du périmètre $100\pi \approx 314{,}2$ mm.
- **Interprétation.** Plus l'angle d'enroulement est grand, plus la courroie touche la poulie, et mieux elle entraîne sans glisser.

## Exercice 2 — Conversions d'angles

**Difficulté : 2/5**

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

**Raisonnement.** Démonstration directe : la proportionnalité entre degrés, radians et tours donne les trois conversions.

**Étape 1, les formules.** Les mesures en degrés et en radians sont proportionnelles :

$$\theta_{\text{rad}} = \theta_{\text{deg}} \times \frac{\pi}{180}$$

Dans l'autre sens, on multiplie par le quotient inverse :

$$\theta_{\text{deg}} = \theta_{\text{rad}} \times \frac{180}{\pi}$$

Pour un nombre de tours $n$, chaque tour compte $2\pi$ rad :

$$\theta_{\text{rad}} = n \times 2\pi$$

**Étape 2, 90° en radians.** On remplace, puis on simplifie la fraction par 90 :

$$90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1{,}571 \text{ rad}$$

**Étape 3, $\frac{5\pi}{6}$ rad en degrés.** On remplace, puis on simplifie par $\pi$ :

$$\frac{5\pi}{6} \times \frac{180}{\pi} = \frac{5 \times 180}{6} = 150°$$

**Étape 4, 0,75 tour en radians.** On calcule $0{,}75 \times 2 = 1{,}5$ :

$$0{,}75 \times 2\pi = 1{,}5\pi \approx 4{,}712 \text{ rad}$$

**Conclusion.** $90° = \frac{\pi}{2}$ rad, $\frac{5\pi}{6}$ rad $= 150°$ et 0,75 tour $= \frac{3\pi}{2}$ rad $\approx 4{,}712$ rad.

:::

```python run
from math import pi, radians, degrees

print(f"90° = {radians(90):.3f} rad (π/2 = {pi / 2:.3f})".replace(".", ","))
print(f"5π/6 rad = {degrees(5 * pi / 6):.0f}°".replace(".", ","))
print(f"0,75 tour = {0.75 * 2 * pi:.3f} rad".replace(".", ","))
```

![1. Les trois angles sur le cercle : 90° = π/2, 150° = 5π/6, 270° = 3π/2. 2. La droite de conversion θ en rad = θ en degrés × π/180, de 0 à 360° : 1,571 rad à 90°, 2,618 rad à 150°, 4,712 rad à 270°](img/radians-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** La conversion $\theta_{\text{rad}} = \theta_{\text{deg}} \times \pi / 180$ passe par l'origine, de coefficient directeur :

  $$\frac{\pi}{180} \approx 0{,}0175$$

- **Lectures.** $90° \to 1{,}571$ rad ; $150° \to 2{,}618$ rad ; $270° \to 4{,}712$ rad ; $360° \to 2\pi \approx 6{,}28$ rad.
- **Interprétation.** Convertir des degrés en radians est une proportionnalité.

## Exercice 3 — Percer six trous sur un cercle

**Difficulté : 3/5**

Une bride porte 6 trous régulièrement répartis sur un cercle de perçage de diamètre 80 mm, centré sur l'origine de la machine. Le premier trou est sur l'axe X.

1. Quel angle sépare deux trous voisins ?
2. Calculer les coordonnées $(X ; Y)$ des six trous à programmer.

**Solution**

1. **Angle entre deux trous.** Le tour complet est partagé en 6 :

   $$\frac{2\pi}{6} = \frac{\pi}{3} \text{ rad} = 60°$$

2. **Coordonnées.** Le trou numéro $k$ (de 0 à 5) est à l'angle $k\frac{\pi}{3}$, sur un cercle de rayon 40 mm. Sur le cercle de rayon 1, ses coordonnées seraient $(\cos ; \sin)$ ; on les multiplie par 40 :

   $$X_k = 40\cos\left(k\frac{\pi}{3}\right) \qquad Y_k = 40\sin\left(k\frac{\pi}{3}\right)$$

   Le cosinus de $\pi / 3$ vaut 0,5 et son sinus environ 0,866. On calcule $40 \times 0{,}5 = 20$ et $40 \times 0{,}866 \approx 34{,}64$ :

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

**Données.** $n = 6$ trous régulièrement répartis ; cercle de perçage de diamètre 80 mm, donc de rayon $R = 40$ mm, centré à l'origine ; trou 0 sur l'axe X.

**On cherche.** L'angle entre deux trous voisins et les coordonnées des six trous.

**Raisonnement.** Démonstration directe : le partage du tour donne l'angle, le cosinus et le sinus donnent les coordonnées.

**Étape 1, les formules.**

:::: calcul La position du trou numéro k
- [3] Le tour complet, $2\pi$ rad, est partagé en $n$ angles égaux :

  $$\alpha = \frac{2\pi}{n}$$

- [3] Le trou $k$ est à l'angle $k\,\alpha$. Sur le cercle de rayon 1, son point image a pour coordonnées $\cos(k\,\alpha)$ et $\sin(k\,\alpha)$.
- [4] Le cercle de perçage est un agrandissement de coefficient $R$ : on multiplie les deux coordonnées par $R$.
- [1] Les coordonnées du trou $k$ :

  $$X_k = R\cos(k\,\alpha) \qquad Y_k = R\sin(k\,\alpha)$$

::::

**Étape 2, l'angle.** On remplace $n$ par 6 :

$$\frac{2\pi}{6} = \frac{\pi}{3} \text{ rad} = 60°$$

**Étape 3, le trou 1.** Le cosinus de 60° vaut $\frac{1}{2}$ et son sinus $\frac{\sqrt{3}}{2}$. L'abscisse :

$$40 \times \frac{1}{2} = 20 \text{ mm}$$

De même pour l'ordonnée, avec le sinus :

$$40 \times \frac{\sqrt{3}}{2} = 20\sqrt{3} \approx 34{,}64 \text{ mm}$$

**Étape 4, les autres trous par les angles associés.** L'angle $\frac{2\pi}{3}$ est $\pi - \frac{\pi}{3}$ : l'abscisse change de signe, et le trou 2 est en $(-20\,;\,34{,}64)$.

L'angle $\frac{4\pi}{3}$ est $\pi + \frac{\pi}{3}$ : le trou 4 est en $(-20\,;\,-34{,}64)$. L'angle $\frac{5\pi}{3}$ donne le même point que $-\frac{\pi}{3}$ : le trou 5 est en $(20\,;\,-34{,}64)$. Les trous 0 et 3 sont en $(40\,;\,0)$ et $(-40\,;\,0)$.

**Conclusion.** Deux trous voisins sont séparés de $\frac{\pi}{3}$ rad (60°) ; les coordonnées sont celles du tableau, avec $Y = \pm 20\sqrt{3} \approx \pm 34{,}64$ mm pour les trous 1, 2, 4 et 5.

:::

```python run
from math import cos, sin, pi

R = 40  # rayon du cercle de perçage, en mm
for k in range(6):
    angle = k * pi / 3
    print(f"trou {k} : X = {R * cos(angle):6.2f} mm ; "
          f"Y = {R * sin(angle):6.2f} mm".replace(".", ","))
```

![Le cercle de perçage de rayon 40 mm et ses six trous espacés de 60°, avec leurs coordonnées : (40 ; 0), (20 ; 34,64), (−20 ; 34,64), (−40 ; 0), (−20 ; −34,64), (20 ; −34,64)](img/radians-graphe-ex2.svg)

**Sur le graphe.**

- **Placement.** Les six trous suivent $X_k = 40\cos(k\pi/3)$ et $Y_k = 40\sin(k\pi/3)$, pour $k = 0, \ldots, 5$.
- **Signes de $X$.** Les trous 2, 3 et 4, à gauche de l'axe vertical, ont $X_k < 0$ (cosinus négatif).
- **Signes de $Y$.** Les trous 4 et 5, sous l'axe horizontal, ont $Y_k < 0$.
- **Interprétation.** Par symétrie, il suffisait de calculer **un seul** trou, le trou 1 : les autres ont les mêmes nombres, au signe près.

## Exercice 4 — Retrouver la position d'un bras de robot

**Difficulté : 3/5**

Un bras de robot de 250 mm tourne autour de l'origine d'un repère orthonormé. Le codeur ne donne que $\cos\theta = -0{,}6$, et l'on sait que le bras pointe **sous** l'axe horizontal ($\sin\theta < 0$).

1. Calculer $\sin\theta$.
2. Calculer les coordonnées $(X ; Y)$ du bout $P$ du bras, puis une mesure de $\theta$ en radians dans $[0 ; 2\pi[$.
3. Le bras fait ensuite un demi-tour. Quelles sont les nouvelles coordonnées ?

**Solution**

1. **Sinus.** D'après la relation $\cos^2\theta + \sin^2\theta = 1$ :

   $$\sin^2\theta = 1 - 0{,}36 = 0{,}64$$

   Donc $\sin\theta = 0{,}8$ ou $\sin\theta = -0{,}8$. Le bras est sous l'axe : $\sin\theta = -0{,}8$.

2. **Coordonnées et angle.** On multiplie par la longueur du bras : $X = 250 \times (-0{,}6) = -150$ mm et $Y = 250 \times (-0{,}8) = -200$ mm.

   Le cosinus et le sinus sont négatifs : $\theta$ est entre $\pi$ et $\frac{3\pi}{2}$. La touche Arccos donne $\alpha \approx 0{,}927$ rad pour $\cos\alpha = 0{,}6$, et $\theta = \pi + \alpha \approx 4{,}069$ rad (environ 233,1°).

3. **Demi-tour.** On ajoute $\pi$ : $\cos(\theta + \pi) = -\cos\theta = 0{,}6$ et $\sin(\theta + \pi) = -\sin\theta = 0{,}8$. Le bout du bras arrive en $(150 ; 200)$, en mm.

::: demonstration

**Données.** Longueur du bras $L = 250$ mm ; $\cos\theta = -0{,}6$ ; $\sin\theta < 0$.

**On cherche.** $\sin\theta$, les coordonnées de $P$, une mesure de $\theta$, puis la position après un demi-tour.

**Raisonnement.** Démonstration directe : la relation fondamentale, le signe donné, puis les angles associés.

**Étape 1, les formules.**

:::: calcul Le sinus, la position et l'angle
- [3] Pour tout réel $\theta$, $\cos^2\theta + \sin^2\theta = 1$. On isole $\sin^2\theta$ :

  $$\sin^2\theta = 1 - \cos^2\theta$$

- [4] Le sinus est négatif, donc on prend l'opposé de la racine carrée :

  $$\sin\theta = -\sqrt{1 - \cos^2\theta}$$

- [3] Le bras est un agrandissement de coefficient $L$ du cercle de rayon 1 :

  $$X = L\cos\theta \qquad Y = L\sin\theta$$

- [4] Soit $\alpha$ l'angle aigu dont le cosinus est l'opposé de $\cos\theta$. Son sinus, positif, est l'opposé de $\sin\theta$, d'après la relation fondamentale.
- [1] Les angles associés donnent $\cos(\pi + \alpha) = -\cos\alpha$ et $\sin(\pi + \alpha) = -\sin\alpha$, donc :

  $$\theta = \pi + \alpha$$

::::

**Étape 2, le demi-tour.** Ajouter $\pi$ change le signe du cosinus et du sinus : les deux coordonnées changent de signe.

**Étape 3, le sinus et la position en nombres.** On remplace le cosinus par $-0{,}6$ :

$$-\sqrt{1 - 0{,}36} = -\sqrt{0{,}64} = -0{,}8$$

Les coordonnées de $P$ sont donc $250 \times (-0{,}6) = -150$ mm et $250 \times (-0{,}8) = -200$ mm.

**Étape 4, l'angle et le demi-tour en nombres.** La touche Arccos, en mode radians, donne 0,927 rad pour un cosinus de 0,6. On ajoute $\pi$ :

$$\pi + 0{,}927 \approx 4{,}069 \text{ rad}$$

Après un demi-tour, les coordonnées sont $(150\,;\,200)$.

**Conclusion.** $\sin\theta = -0{,}8$ ; le bout du bras est en $(-150 ; -200)$, en mm, pour $\theta \approx 4{,}069$ rad ; après un demi-tour, il est en $(150 ; 200)$, symétrique par rapport à l'origine.

:::

```python run
from math import pi, acos, sqrt, cos, sin

ARM = 250        # mm, length of the arm
COSINE = -0.6    # given by the encoder


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")

sine = -sqrt(1 - COSINE ** 2)  # negative: the arm points below the axis
angle = pi + acos(-COSINE)
print(f"sin θ = {fr(sine, 1)} ; θ ≈ {fr(angle)} rad")
print(f"P({fr(ARM * COSINE, 0)} ; {fr(ARM * sine, 0)}) mm")
print(f"après un demi-tour : ({fr(ARM * cos(angle + pi), 0)} ; {fr(ARM * sin(angle + pi), 0)}) mm")
```

![Exercice 4 : bras de 250 mm articulé à l'origine ; position P, avec cos θ = −0,6 et sin θ = −0,8 : P(−150 ; −200), θ ≈ 4,069 rad (233,1°) ; position symétrique P' par rapport à l'origine, angle θ + π : P'(150 ; 200)](img/radians-bras.svg)

**Sur le graphe.**

- **Bras bleu.** Il pointe en bas à gauche : $X$ et $Y$ sont négatifs, comme $\cos\theta$ et $\sin\theta$.
- **Arc violet.** L'angle $\theta \approx 4{,}069$ rad, un peu plus d'un demi-tour.
- **Tirets verts.** Après un demi-tour, le bout du bras est en $P'(150 ; 200)$, symétrique de $P$ par rapport à l'origine.
- **Interprétation.** Le cosinus seul laisse deux positions possibles, $(-150 ; 200)$ et $(-150 ; -200)$ : il faut le signe du sinus pour choisir.

## Exercice 5 — Régler un plateau tournant à 8 postes

**Difficulté : 4/5**

Un plateau tournant fait passer des pièces d'un poste de travail au suivant. Il compte 8 postes régulièrement répartis, et les pièces sont posées à 0,4 m de l'axe. Le constructeur annonce un **pas**, c'est-à-dire le passage d'un poste au suivant, en 0,5 s. Au-delà de 0,5 m/s de vitesse moyenne, les pièces glissent sur le plateau.

Chaque poste travaille 2 s pendant que le plateau est arrêté.

1. De quel angle, en radians, le plateau tourne-t-il à chaque pas ? Quelle est sa vitesse angulaire moyenne ?
2. Quelle est la vitesse moyenne d'une pièce ? Glisse-t-elle ?
3. Quelle durée minimale faut-il donner au pas ? Calculer la cadence, en pièces par heure, avec le pas de 0,5 s, puis avec ce nouveau pas.

**Solution**

1. **Angle et vitesse angulaire.** Le tour est partagé en 8 :

   $$\Delta\theta = \frac{2\pi}{8} = \frac{\pi}{4} \approx 0{,}785 \text{ rad}$$

   Cet angle est parcouru en 0,5 s, donc $\omega \approx 0{,}785 / 0{,}5 \approx 1{,}571$ rad/s.
2. **Vitesse des pièces.** $v = r\,\omega = 0{,}4 \times 1{,}571 \approx 0{,}628$ m/s, plus que 0,5 m/s : **les pièces glissent**.
3. **Durée minimale.** Une pièce parcourt l'arc $0{,}4 \times 0{,}785 \approx 0{,}314$ m. À 0,5 m/s au plus, il faut au moins $0{,}314 / 0{,}5 \approx 0{,}628$ s.

   Une pièce sort à chaque cycle (travail plus pas). Le cycle passe de 2,5 s à environ 2,628 s, et la cadence de 1 440 à 1 369 pièces par heure.

::: demonstration

**Données.** $n = 8$ postes ; rayon $r = 0{,}4$ m ; durée annoncée du pas $t = 0{,}5$ s ; vitesse maximale $v_{\max} = 0{,}5$ m/s ; travail $t_w = 2$ s par poste.

**On cherche.** L'angle $\Delta\theta$ d'un pas, la vitesse angulaire $\omega$, la vitesse $v$ d'une pièce, la durée minimale $t_{\min}$ du pas et les deux cadences.

**Raisonnement.** Démonstration directe : partage du tour, définition de la vitesse angulaire, relation $v = r\,\omega$, longueur d'arc $\ell = r\,\Delta\theta$.

**Étape 1, l'angle et les vitesses.** Un tour vaut $2\pi$ rad, partagé en $n$ angles égaux :

$$\Delta\theta = \frac{2\pi}{n}$$

La vitesse angulaire moyenne est l'angle parcouru divisé par la durée :

$$\omega = \frac{\Delta\theta}{t}$$

Une pièce à la distance $r$ de l'axe a pour vitesse :

$$v = r\,\omega$$

**Étape 2, la durée minimale et la cadence.** Pendant un pas, une pièce parcourt l'arc $r\,\Delta\theta$. Sa vitesse moyenne reste sous $v_{\max}$ si la durée est au moins :

$$t_{\min} = \frac{r\,\Delta\theta}{v_{\max}}$$

Une pièce sort à chaque cycle de travail et de pas. En une durée $T_h$ d'une heure, le nombre de pièces est :

$$c = \frac{T_h}{t_w + t}$$

**Étape 3, l'angle et les vitesses en nombres.** L'angle d'un pas :

$$\frac{2\pi}{8} = \frac{\pi}{4} \approx 0{,}785 \text{ rad}$$

La vitesse angulaire :

$$\frac{\pi}{4 \times 0{,}5} = \frac{\pi}{2} \approx 1{,}571 \text{ rad/s}$$

La vitesse d'une pièce :

$$0{,}4 \times 1{,}571 \approx 0{,}628 \text{ m/s}$$

Or $0{,}628 > 0{,}5$ : les pièces glissent.

**Étape 4, la durée minimale en nombres.** L'arc mesure $0{,}4 \times \frac{\pi}{4} = 0{,}1\pi$ m, soit environ 0,314 m :

$$\frac{0{,}1\pi}{0{,}5} = 0{,}2\pi \approx 0{,}628 \text{ s}$$

**Étape 5, les cadences en nombres.** Une heure dure 3 600 s. Avec le pas annoncé, $3\,600 / 2{,}5 = 1\,440$ pièces par heure. Avec le pas minimal, $3\,600 / 2{,}628 \approx 1\,369$ pièces par heure (arrondi par défaut, car une pièce entamée ne compte pas).

**Conclusion.** Le pas fait $\frac{\pi}{4}$ rad ; en 0,5 s, les pièces vont à 0,628 m/s et glissent. Il faut un pas d'au moins 0,628 s, et la cadence passe de 1 440 à 1 369 pièces par heure.

:::

```python run
from math import pi, floor

STATIONS = 8
RADIUS = 0.4        # m, distance of the parts to the axis
STEP_TIME = 0.5     # s, announced by the maker
MAX_SPEED = 0.5     # m/s, beyond it the parts slide
WORK_TIME = 2       # s, work at each station
SECONDS_PER_HOUR = 3600


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")

step_angle = 2 * pi / STATIONS
omega = step_angle / STEP_TIME
speed = RADIUS * omega
print(f"pas : {fr(step_angle)} rad ; ω ≈ {fr(omega)} rad/s ; v ≈ {fr(speed)} m/s ; glisse : {'oui' if speed > MAX_SPEED else 'non'}")
arc = RADIUS * step_angle
min_time = arc / MAX_SPEED
print(f"arc ≈ {fr(arc)} m ; durée minimale ≈ {fr(min_time)} s")
before = floor(SECONDS_PER_HOUR / (WORK_TIME + STEP_TIME))
after = floor(SECONDS_PER_HOUR / (WORK_TIME + min_time))
print(f"cadence : {before} pièces/h, puis {after} pièces/h")
```

![Exercice 5 : plateau tournant à 8 postes, vu de dessus, pièces à 0,4 m de l'axe ; d'un poste au suivant, π/4 rad ; arc parcouru par une pièce 0,4 × π/4 ≈ 0,314 m ; en 0,5 s, v ≈ 0,628 m/s, plus que 0,5 m/s ; il faut au moins 0,628 s](img/radians-plateau.svg)

**Sur le graphe.**

- **Huit postes.** Deux postes voisins sont séparés de $\frac{\pi}{4}$ rad (arc violet), un huitième de tour.
- **Arc orange.** Le trajet d'une pièce du poste 1 au poste 2 : 0,314 m.
- **Vitesse.** Parcourir 0,314 m en 0,5 s, c'est 0,628 m/s : trop vite pour la limite de 0,5 m/s.
- **Interprétation.** La durée minimale dépend aussi du rayon : avec des pièces deux fois plus loin de l'axe, l'arc doublerait, et la durée minimale aussi.

## Exercice 6 — Transmission par poulies

**Difficulté : 4/5**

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

   On repasse en tours par minute :

   $$N_b = \frac{60{,}7 \times 60}{2\pi} \approx 580 \text{ tr/min}$$

   Le rapport vaut :

   $$\frac{580}{1450} = 0{,}4 = \frac{80}{200}$$

   C'est le **rapport de transmission**, égal au rapport des diamètres : celui de la poulie motrice divisé par celui de la poulie de broche. Son inverse, $1 / 0{,}4 = 2{,}5$, est le **rapport de réduction** : la broche tourne 2,5 fois moins vite que le moteur.

4. **Vitesse de coupe.** Avec la formule d'atelier :

   $$V_c = \frac{\pi \times 63 \times 580}{1000} \approx 114{,}8 \text{ m/min}$$

   C'est dans la plage 100 à 140 m/min : **la transmission convient**. Les diamètres possibles vont de

   $$D_{\min} = \frac{100 \times 1000}{\pi \times 580} \approx 54{,}9 \text{ mm}$$

   à

   $$D_{\max} = \frac{140 \times 1000}{\pi \times 580} \approx 76{,}8 \text{ mm}$$

::: demonstration

**Données.** $N_m = 1450$ tr/min ; poulie motrice $D_1 = 80$ mm ; poulie de broche $D_2 = 200$ mm ; courroie sans glissement. Fraise $D = 63$ mm ; vitesse de coupe conseillée de 100 à 140 m/min.

**On cherche.** $\omega_m$, la vitesse $v$ de la courroie, la fréquence $N_b$ de la broche, puis la vitesse de coupe $V_c$ et les fraises qui conviennent.

**Raisonnement.** Démonstration directe : de la vitesse angulaire du moteur à la vitesse de coupe, par la vitesse commune de la courroie.

**Étape 1, de la poulie motrice à la courroie.** Un tour vaut $2\pi$ rad et une minute 60 s :

$$\omega_m = \frac{2\pi N_m}{60}$$

La courroie a la vitesse périphérique de la poulie motrice, de rayon $r_1$ :

$$v = r_1\,\omega_m$$

**Étape 2, de la courroie à la broche.** Sans glissement, la poulie de broche, de rayon $r_2$, a la même vitesse périphérique :

$$\omega_b = \frac{v}{r_2}$$

On repasse en tours par minute :

$$N_b = \frac{60\,\omega_b}{2\pi}$$

**Étape 3, la vitesse de coupe.** Un point de la fraise parcourt $\pi D$ à chaque tour. Avec $D$ en millimètres et $V_c$ en mètres par minute :

$$V_c = \frac{\pi D N_b}{1000}$$

On isole $D$ pour trouver le diamètre qui donne une vitesse voulue :

$$D = \frac{1000\,V_c}{\pi N_b}$$

**Étape 4, la courroie et la broche en nombres.** La vitesse angulaire du moteur :

$$\frac{2\pi \times 1450}{60} \approx 151{,}8 \text{ rad/s}$$

La vitesse de la courroie, avec un rayon de 0,040 m :

$$0{,}040 \times 151{,}8 \approx 6{,}07 \text{ m/s}$$

La vitesse angulaire de la broche, avec un rayon de 0,100 m :

$$\frac{6{,}07}{0{,}100} \approx 60{,}7 \text{ rad/s}$$

En tours par minute, sans arrondi intermédiaire, on trouve $1450 \times 80 / 200 = 580$ tr/min.

**Étape 5, la coupe en nombres.** Pour la fraise de 63 mm :

$$\frac{\pi \times 63 \times 580}{1000} \approx 114{,}8 \text{ m/min}$$

Les vitesses de 100 et 140 m/min correspondent à des diamètres d'environ 54,9 mm et 76,8 mm.

**Conclusion.** La broche tourne à 580 tr/min, avec un rapport de $0{,}4$. La fraise de 63 mm coupe à environ 114,8 m/min, dans la plage conseillée. Les fraises d'environ 54,9 à 76,8 mm conviennent.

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
      f"courroie = {belt_speed:.2f} m/s".replace(".", ","))
print(f"broche : {spindle_speed_rpm:.0f} tr/min "
      f"(rapport {speed_ratio:.2f}) ; Vc = {cutting_speed:.1f} m/min".replace(".", ","))
print(f"diamètres possibles : {min_diameter:.1f} à {max_diameter:.1f} mm".replace(".", ","))
```

![La vitesse de coupe Vc = π D × 580 / 1000 en fonction du diamètre D de la fraise, de 0 à 100 mm ; la bande conseillée de 100 à 140 m/min ; la fraise de 63 mm donne 114,8 m/min ; les diamètres de 54,9 à 76,8 mm restent dans la bande](img/radians-graphe-ex3.svg)

**Sur le graphe.**

- **Droite.** À $N = 580$ tr/min fixé, $V_c = \pi D N / 1000$ est **proportionnelle** au diamètre.
- **Bande verte.** La plage conseillée, $100 \leq V_c \leq 140$ m/min.
- **Lecture.** La fraise de 63 mm donne $V_c = \pi \times 63 \times 580 / 1000 \approx 114{,}8$ m/min, dans la bande.
- **Bornes.** La droite entre dans la bande à $D \approx 54{,}9$ mm et en sort à $D \approx 76{,}8$ mm.
- **Interprétation.** Pour une fraise plus petite ou plus grosse, il faudrait changer de poulies.

**La vitesse de coupe se règle par la transmission : on part du catalogue d'outils, et on remonte jusqu'aux diamètres des poulies avec v = r ω.**

## Exercice 7 — Régler la lubrification d'une presse à bielle-manivelle (exercice pivot : production)

**Difficulté : 5/5**

**Énoncé.** Dans une presse mécanique, une manivelle $OA$ de 50 mm tourne autour du point fixe $O$. Une bielle $AB$ de 200 mm relie $A$ au coulisseau $B$, guidé sur un axe qui passe par $O$. On repère la manivelle par l'angle $\theta$ entre $[OA)$ et cet axe ; la position du coulisseau est $x = OB$.

Dans la machine, l'axe est vertical et la manivelle est en bas : le coulisseau descend quand il se rapproche de $O$. Le schéma est dessiné couché, avec cet axe à l'horizontale.

L'automate doit déclencher un jet de lubrifiant quand le coulisseau passe au **milieu de sa course**, en descente. Le programmeur propose de le régler à $\theta = \frac{\pi}{2}$.

![Exercice 7, la presse à bielle-manivelle (schéma à l'échelle) : manivelle OA de 50 mm qui tourne autour de O, bielle AB de 200 mm, coulisseau B guidé sur l'axe ; la position x = OB va de 250 mm (point mort haut, θ = 0) à 150 mm (point mort bas, θ = π) ; dessinée ici à θ ≈ 82,8°, où x = 200 mm, le milieu de la course](img/radians-presse.svg)

**Rappel.** La [trigonométrie dans le triangle rectangle](trigonometrie-triangle.md) : on note $H$ le projeté de $A$ sur l'axe. Si $\theta$ est aigu, le triangle $OHA$ est rectangle en $H$, donc $OH = 50\cos\theta$ et $AH = 50\sin\theta$. Avec le cercle trigonométrique, le point $A$ a pour coordonnées $50\cos\theta$ et $50\sin\theta$ pour tout réel $\theta$, même quand elles sont négatives.

**Rappel.** Le [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : dans le triangle $AHB$, rectangle en $H$, $AB^2 = AH^2 + HB^2$.

1. Montrer que $x(\theta) = 50\cos\theta + \sqrt{200^2 - 2\,500\sin^2\theta}$.
2. Calculer $x(0)$ et $x(\pi)$ : ce sont le **point mort haut** (PMH sur les dessins) et le **point mort bas** (PMB), les deux positions extrêmes. En déduire la course et la position du milieu.
3. Calculer $x\left(\frac{\pi}{2}\right)$. Le réglage du programmeur convient-il ?
4. Trouver l'angle $\theta$ de $[0 ; \pi]$ pour lequel le coulisseau est au milieu de la course. La presse fait 60 coups par minute : combien de temps après le point mort haut faut-il déclencher le jet ?

**Solution**

1. **Position.** L'abscisse de $H$ est $50\cos\theta$ et $AH^2 = 2\,500\sin^2\theta$. Dans le triangle $AHB$, $HB = \sqrt{200^2 - 2\,500\sin^2\theta}$. On ajoute $HB$ à l'abscisse de $H$ pour obtenir $x$.
2. **Points morts.** $x(0) = 50 + 200 = 250$ mm ; $x(\pi) = -50 + 200 = 150$ mm. La course vaut 100 mm, et le milieu est à $x = 200$ mm.
3. **À $\frac{\pi}{2}$.** $x = 0 + \sqrt{40\,000 - 2\,500} = \sqrt{37\,500} \approx 193{,}65$ mm : le coulisseau a **déjà dépassé** le milieu de 6,35 mm. Le réglage ne convient pas.
4. **Angle du milieu.** On résout $x(\theta) = 200$ : on trouve $\cos\theta = 0{,}125$, d'où $\theta \approx 1{,}445$ rad (environ 82,8°).

   À 60 coups par minute, la manivelle fait un tour par seconde. Le jet doit partir $1{,}445 / (2\pi) \approx 0{,}230$ s après le point mort haut, et non 0,25 s.

::: demonstration

**Données.** $OA = r = 50$ mm ; $AB = L = 200$ mm ; $B$ sur l'axe du coulisseau, qui passe par $O$ ; 60 coups par minute.

**On cherche.** L'expression de $x(\theta)$, les points morts, $x\left(\frac{\pi}{2}\right)$, puis l'angle et l'instant du milieu de course.

**Raisonnement.** Démonstration directe : coordonnées du point $A$ sur le cercle, théorème de Pythagore dans le triangle $AHB$, puis résolution d'une équation en $\cos\theta$.

**Étape 1, l'expression de $x$.** Dans le repère d'origine $O$ et d'axe l'axe du coulisseau, $A$ a pour coordonnées $(r\cos\theta ; r\sin\theta)$.

:::: calcul La position du coulisseau
- [3] Le projeté $H$ de $A$ sur l'axe a pour abscisse $r\cos\theta$, négative au-delà de $\pi / 2$. Dans tous les cas, $AH^2 = r^2\sin^2\theta$.
- [3] Le triangle $AHB$ est rectangle en $H$ (il est aplati en $0$ et en $\pi$, où $AH$ est nul). D'après le théorème de Pythagore :

  $$HB^2 = L^2 - AH^2$$

- [4] On remplace $AH^2$ par $r^2\sin^2\theta$ :

  $$HB^2 = L^2 - r^2\sin^2\theta$$

- [1] $B$ vient après $H$ dans le sens de l'axe, car $L > r$. On ajoute $HB$ à l'abscisse de $H$ :

  $$x(\theta) = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$$

::::

**Étape 2, les positions particulières.** Le sinus est nul en $0$ et en $\pi$ ; le cosinus y vaut 1 et $-1$ :

$$x(0) = L + r \qquad x(\pi) = L - r$$

Le milieu de la course est donc à la distance $L$ de $O$. En $\frac{\pi}{2}$, le cosinus est nul et le sinus vaut 1 :

$$x\left(\frac{\pi}{2}\right) = \sqrt{L^2 - r^2}$$

**Étape 3, l'équation du milieu.** On pose $u = \cos\theta$.

:::: calcul Résoudre x(θ) = L
- [3] On isole la racine carrée, avec $\sin^2\theta = 1 - u^2$ :

  $$\sqrt{L^2 - r^2(1 - u^2)} = L - r\,u$$

- [4] Le membre de droite est positif, car $u \leq 1$ et $r < L$. Deux nombres positifs sont égaux quand leurs carrés le sont :

  $$L^2 - r^2 + r^2 u^2 = L^2 - 2L\,r\,u + r^2 u^2$$

- [4] On retire $L^2$ et $r^2 u^2$ aux deux membres :

  $$-r^2 = -2L\,r\,u$$

- [1] On divise par $-2L\,r$, qui n'est pas nul :

  $$\cos\theta = \frac{r}{2L}$$

::::

La manivelle fait un tour, $2\pi$ rad, pendant la période $T$. La durée est proportionnelle à l'angle :

$$t = \frac{\theta}{2\pi} \times T$$

**Étape 4, les positions en nombres.** Les points morts sont à $200 + 50 = 250$ mm et à $200 - 50 = 150$ mm. La course vaut 100 mm et son milieu est à 200 mm. En $\frac{\pi}{2}$ :

$$\sqrt{40\,000 - 2\,500} = \sqrt{37\,500} \approx 193{,}65 \text{ mm}$$

Or $193{,}65 < 200$ : en descente, le coulisseau a déjà passé le milieu, de $200 - 193{,}65 = 6{,}35$ mm.

**Étape 5, l'angle et l'instant en nombres.** Le cosinus cherché vaut :

$$\frac{50}{2 \times 200} = 0{,}125$$

Sur $[0 ; \pi]$, un seul réel convient. La touche Arccos, en mode radians, donne 1,445 rad, soit environ 82,8°. À 60 coups par minute, un tour dure 1 s :

$$\frac{1{,}445}{2\pi} \approx 0{,}230 \text{ s}$$

**Conclusion.** Le milieu de la course (200 mm) est atteint à $\theta \approx 1{,}445$ rad (82,8°), soit 0,230 s après le point mort haut. À $\frac{\pi}{2}$, le coulisseau est à 193,65 mm, déjà 6,35 mm plus bas.

:::

```python run
from math import pi, cos, sin, sqrt, acos, degrees

CRANK = 50            # mm, OA
ROD = 200             # mm, AB
STROKES_PER_MIN = 60
SECONDS_PER_MIN = 60


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def position(theta):
    return CRANK * cos(theta) + sqrt(ROD ** 2 - (CRANK * sin(theta)) ** 2)

top, bottom = position(0), position(pi)
middle = (top + bottom) / 2
print(f"PMH {fr(top, 0)} mm ; PMB {fr(bottom, 0)} mm ; milieu {fr(middle, 0)} mm")
at_right_angle = position(pi / 2)
print(f"x(π/2) ≈ {fr(at_right_angle)} mm, soit {fr(middle - at_right_angle)} mm sous le milieu")
cosine = (middle ** 2 - ROD ** 2 + CRANK ** 2) / (2 * CRANK * middle)  # from (x - r c)² = L² - r² (1 - c²)
theta = acos(cosine)
period = SECONDS_PER_MIN / STROKES_PER_MIN
print(f"cos θ = {fr(cosine, 3)} ; θ ≈ {fr(theta, 3)} rad ({fr(degrees(theta), 1)}°)")
print(f"jet à {fr(theta / (2 * pi) * period, 3)} s après le PMH ; contrôle x(θ) = {fr(position(theta))} mm")
```

![Exercice 7 : position x(θ) = 50 cos θ + √(200² − (50 sin θ)²) du coulisseau, en mm, pour θ de 0 à 2π ; à θ = π/2, x ≈ 193,65 mm, déjà sous le milieu de la course (200 mm) ; le milieu est atteint à θ ≈ 1,445 rad (82,8°) à la descente et ≈ 4,838 rad (277,2°) à la remontée](img/radians-presse-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La position du coulisseau sur un tour : elle descend du point mort haut (250 mm) au point mort bas (150 mm), puis remonte.
- **Ligne verte.** Le milieu de la course, 200 mm.
- **Point rouge.** À $\frac{\pi}{2}$, la courbe est déjà sous la ligne verte : 193,65 mm.
- **Points violets.** La courbe coupe la ligne verte en 1,445 rad à la descente, et en $2\pi - 1{,}445 \approx 4{,}838$ rad à la remontée.
- **Interprétation.** La courbe n'est pas une sinusoïde parfaite : l'inclinaison de la bielle fait passer le milieu de la course avant le quart de tour.

**Décision : on règle le jet de lubrifiant à θ ≈ 82,8° (1,445 rad), soit 0,230 s après le point mort haut. À 90°, le coulisseau a déjà dépassé le milieu de 6,35 mm.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Convertissez 135° en radians.
2. Une roue de 30 cm de rayon tourne de 2 rad. Quelle est la longueur de l'arc parcouru par un point de son bord ?
3. Une broche tourne à 1200 tr/min. Quelle est sa vitesse angulaire, en rad/s ?
4. Un réel a pour cosinus 0,28, et son sinus est négatif. Calculez ce sinus.
5. Cette question vient du cours sur le triangle rectangle. L'hypoténuse mesure 10 cm et un angle aigu mesure 30°. Combien mesure le côté opposé à cet angle ?

**Solution**

1. **3π/4 rad, soit environ 2,356 rad.** 135 divisé par 180 donne 0,75, et 0,75 fois π donne 3π/4. À revoir : [Degrés et radians](#degres-et-radians).
2. **60 cm.** On multiplie le rayon par l'angle en radians : 30 fois 2. À revoir : [Longueur d'arc](#longueur-d-arc).
3. **Environ 125,7 rad/s.** 1200 tours par minute font 20 tours par seconde, et 20 fois 2π donne 40π. À revoir : [Vitesse angulaire et vitesse périphérique](#vitesse-angulaire-et-vitesse-peripherique).
4. **−0,96.** Le carré de 0,28 est 0,0784. Il reste 0,9216, qui est le carré de 0,96, et on garde le signe moins. À revoir : [La relation fondamentale et les angles associés](#la-relation-fondamentale-et-les-angles-associes).
5. **5 cm.** Le sinus de 30° vaut 0,5, et 10 fois 0,5 donne 5. À revoir : [Trigonométrie du triangle rectangle](trigonometrie-triangle.md).

## L'essentiel

- Un angle en radians est une longueur d'arc sur le cercle de rayon 1 :
  - $\boldsymbol{\theta = \dfrac{\ell}{r}}$
  - $\boldsymbol{\pi \text{ rad} = 180°}$
- Sur le cercle trigonométrique, cos et sin sont les coordonnées du point qui tourne, pour tout angle :
  - $\boldsymbol{\cos^2\theta + \sin^2\theta = 1}$
- Les symétries du cercle donnent les angles associés, par exemple :
  - $\boldsymbol{\cos(\pi - \theta) = -\cos\theta}$
  - $\boldsymbol{\sin(\pi - \theta) = \sin\theta}$
- Vitesse angulaire en rad/s, puis vitesse d'un point en m/s :
  - $\boldsymbol{\omega = \dfrac{2\pi N}{60}}$
  - $\boldsymbol{v = r\,\omega}$
- À quoi cela sert : régler une vitesse de coupe, choisir des poulies, percer des trous sur un cercle.
- Image mentale : le rayon qui balaie le cercle ; cos est son ombre horizontale, sin son ombre verticale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une longueur d'arc | $\ell = r\,\theta$ : rayon fois angle en radians | Exercice 1 |
| Convertir degrés ↔ radians | $\times \frac{\pi}{180}$ ou $\times \frac{180}{\pi}$ | Exercice 2 |
| Convertir tr/min → rad/s | $\omega = \frac{2\pi N}{60}$, avec $N$ en tr/min | Exemple travaillé |
| Calculer une vitesse de coupe | $v = r\,\omega$ en m/s, ou $V_c = \frac{\pi D N}{1000}$ en m/min avec $D$ en mm | Exemple travaillé, exercice 6 |
| Placer des trous sur un cercle | $X = R\cos\theta$, $Y = R\sin\theta$, avec $R$ le rayon du cercle | Exercice 3 |
| Trouver $\sin\theta$ à partir de $\cos\theta$ | $\cos^2\theta + \sin^2\theta = 1$, puis le signe | Exercice 4 |
| Limiter la vitesse d'une pièce qui tourne | $\ell = r\,\Delta\theta$, $t \geq \ell / v_{\max}$ | Exercice 5 |
| Calculer un rapport de transmission | $\frac{N_{\text{sortie}}}{N_{\text{entrée}}} = \frac{D_{\text{motrice}}}{D_{\text{réceptrice}}}$ | Exercice 6 |
| Suivre un mécanisme bielle-manivelle | $x = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$, avec $r$ la manivelle et $L$ la bielle | Exercice 7 |
| Trouver un cosinus au-delà de 90° | valeur remarquable, puis symétrie du cercle | Les formules |

# Ressources et liens

## Sources du cours

- [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf) : preuves « La règle de conversion des degrés en radians », « La longueur d'un arc de rayon r », « De la fréquence de rotation à la vitesse périphérique ».
- [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) : preuves « La relation fondamentale et les trois symétries » et « Le cosinus et le sinus de 45°, 60° et 30° ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Le cours, trigonométrie, première](https://youtu.be/wJjb3CSS3cg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer du radian au degré et réciproquement, première](https://youtu.be/-fu9bSBKM00)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Lire une valeur sur le cercle trigonométrique, première](https://youtu.be/NGZKQf9eLyg)
- [YouTube — radians et cercle trigonométrique, cours et exemples](https://www.youtube.com/results?search_query=radians+cercle+trigonom%C3%A9trique+premi%C3%A8re)
- [YouTube — vitesse de coupe et fréquence de rotation en usinage](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+usinage)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
