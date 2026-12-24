---
id: Timmy-MAT-TRI-FADD-001
titre: Formules d'addition : enchaîner deux rotations, additionner deux vibrations
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, formules d'addition, duplication, trigonométrie, vibrations, déphasage]
metiers: [Maintenance, Électricité, Programmation machine-outil]
ordre: 3
resume: On connaît le cosinus et le sinus de deux angles. Les formules d'addition donnent ceux de leur somme, sans calculatrice. Elles servent à faire tourner un point, à passer d'un angle à son double et à remplacer deux vibrations de même rythme par une seule.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) · **Sert à** : [nombres complexes](nombres-complexes.md) (Tle), où ces formules deviennent $e^{ia} \cdot e^{ib} = e^{i(a+b)}$ → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes et trigonométrie : formules d'addition et de duplication à partir du produit scalaire (aussi en terminale STI2D ; fiche F111 du BUT)

**À la fin de ce cours, vous saurez :**

- calculer le cosinus et le sinus d'une somme d'angles (exercices 1 et 2) ;
- passer d'un angle à son double (exercices 3 et 4) ;
- faire tourner un point autour de l'origine (exercice 5) ;
- remplacer deux vibrations par une seule et trouver son amplitude (exercice 6) ;
- calculer la puissance moyenne d'un moteur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un point qui tourne deux fois

Sur une grande roue, une nacelle tourne d'un certain angle, s'arrête, puis tourne encore. On sait où chaque mouvement la mènerait s'il était seul. Peut-on en déduire où elle arrive après les deux ?

<!-- zone-niveau point-tourne-deux-fois : Seconde → Terminale -->
::: niveau Seconde
Dans un repère orthonormé, on trace le cercle de centre $O$ et de rayon 1. Le rayon $[OM]$ fait un angle aigu $a$ avec l'axe horizontal. Dans le triangle rectangle d'hypoténuse $OM = 1$, le côté adjacent vaut $\cos a$ et le côté opposé $\sin a$ : le point $M$ a pour coordonnées $(\cos a \,; \sin a)$.

Faisons tourner $M$ une deuxième fois sur le cercle, d'un angle aigu $b$, sans dépasser 90° ($a + b < 90°$). Le même triangle rectangle donne le point d'arrivée : $(\cos(a + b) \,; \sin(a + b))$.

La question est simple : **peut-on calculer ces nouvelles coordonnées à partir de $\cos a$, $\sin a$, $\cos b$ et $\sin b$ ?** La réponse est oui. Avec $a = 30°$ et $b = 45°$, on obtiendra ainsi $\cos 75° \approx 0{,}259$. En Première, ce cercle devient le **cercle trigonométrique**.
:::

::: niveau Première
Sur le cercle trigonométrique, l'image du réel $a$ est le point $M$ atteint en tournant de $a$ radians depuis $I(1 \,; 0)$. Par définition, $M$ a pour coordonnées $(\cos a \,; \sin a)$ : le cosinus est son abscisse, le sinus son ordonnée.

Faisons-le tourner une deuxième fois, de $b$ radians. Il arrive au même endroit qu'après une seule rotation de $a + b$ : c'est l'image du réel $a + b$, de coordonnées $(\cos(a + b) \,; \sin(a + b))$.

La question des formules d'addition, étudiées en Terminale, est simple : **peut-on calculer ces coordonnées à partir de $\cos a$, $\sin a$, $\cos b$ et $\sin b$ ?** La réponse est oui. On connaît les valeurs remarquables en $\frac{\pi}{6}$, $\frac{\pi}{4}$ et $\frac{\pi}{3}$ ; les formules en donnent beaucoup d'autres, comme celles de $\frac{\pi}{12}$, soit 15°.
:::

::: niveau Terminale
Sur le cercle trigonométrique (rayon 1), un point part de $(1 \,; 0)$ et tourne d'un angle $a$. Il arrive en $(\cos a \,; \sin a)$. Le cosinus est sa projection sur l'axe horizontal, le sinus sa projection sur l'axe vertical.

Faisons-le tourner une deuxième fois, d'un angle $b$. Il arrive au même endroit qu'après une seule rotation de $a + b$, donc en $(\cos(a + b) \,; \sin(a + b))$.

La question des formules d'addition est simple : **peut-on calculer ces nouvelles projections à partir de $\cos a$, $\sin a$, $\cos b$ et $\sin b$ ?** La réponse est oui. On connaît les valeurs exactes pour 30°, 45° et 60°, et les formules en donnent beaucoup d'autres.
:::

```mermaid
flowchart TB
    A["Départ<br/>(1 ; 0)"] -- "tourner de a" --> B["(cos a ; sin a)"]
    B -- "tourner de b" --> C["Arrivée<br/>cos(a+b)<br/>sin(a+b)"]
    A -. "une rotation de a + b" .-> C
```

::: facile
Un point tourne sur le cercle d'un angle $a$.
Puis il tourne encore d'un angle $b$.
Il arrive au point de l'angle $a + b$.
On cherche le **cosinus** et le **sinus** de $a + b$.
On veut les calculer avec les cosinus et les sinus de $a$ et de $b$.
:::

## Les angles s'additionnent, les cosinus non

<!-- zone-niveau angles-additionnent-cosinus-non : Seconde → Terminale -->
::: niveau Seconde
Le réflexe naturel serait d'écrire $\cos(a + b) = \cos a + \cos b$. C'est faux : dans un triangle rectangle, le côté adjacent est plus court que l'hypoténuse, donc un cosinus reste inférieur à 1. Or $\cos 30° \approx 0{,}866$ donne $\cos 30° + \cos 30° \approx 1{,}732$, alors que la calculatrice donne $\cos 60° = 0{,}5$.

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal. Entre 0° et 90°, le point monte le long du cercle : son abscisse **diminue** pendant que son ordonnée augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
:::

::: niveau Première
Le réflexe naturel serait d'écrire $\cos(a + b) = \cos a + \cos b$. C'est faux : le cosinus d'un réel est l'abscisse d'un point du cercle trigonométrique, il reste entre $-1$ et 1. Or $\cos 0 = 1$, donc $\cos 0 + \cos 0 = 2$, alors que $\cos(0 + 0) = 1$.

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal. Entre 0° et 90°, le point monte le long du cercle : son abscisse **diminue** pendant que son ordonnée augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
:::

::: niveau Terminale
Le réflexe naturel serait d'écrire $\cos(a + b) = \cos a + \cos b$. C'est faux : un cosinus ne dépasse jamais 1, alors que $\cos 0 + \cos 0 = 2$.

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal. Entre 0° et 90°, le point monte le long du cercle : sa projection horizontale **diminue** pendant que sa projection verticale augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
:::

::: facile
Attention : $\cos(a + b)$ est **différent** de $\cos a + \cos b$.
Un cosinus est toujours plus petit que 1, ou égal à 1.
Or $\cos 0 + \cos 0 = 2$.
Quand le point monte sur le cercle, son cosinus **baisse**.
Le résultat dépend donc aussi des **sinus**.
:::

## Une rotation conserve les combinaisons de vecteurs

Pour trouver la formule, il suffit de savoir ce que la rotation d'angle $b$ fait aux deux vecteurs de la base orthonormée $(\vec{\imath}, \vec{\jmath})$ (dessin 2 ci-dessous) :

- le vecteur $\vec{\imath}(1 \,; 0)$ tourne de $b$ et devient le vecteur de coordonnées $(\cos b \,; \sin b)$ ;
- le vecteur $\vec{\jmath}(0 \,; 1)$, qui est un quart de tour plus loin, devient le vecteur de coordonnées $(-\sin b \,; \cos b)$.

Or le vecteur $\overrightarrow{OM}(\cos a \,; \sin a)$ s'écrit $\cos a\,\vec{\imath} + \sin a\,\vec{\jmath}$. Une rotation **conserve** ce genre de combinaison : l'image d'une somme de vecteurs est la somme des images. On l'a vu en [matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md) : c'est ce qu'on appelle une transformation **linéaire**.

![1. Sur le cercle trigonométrique, le point part de (1 ; 0), tourne de a jusqu'à (cos a ; sin a), puis de b jusqu'à (cos(a+b) ; sin(a+b)), dont on lit les projections. 2. La rotation de b envoie la flèche (1 ; 0) sur (cos b ; sin b) et la flèche (0 ; 1) sur (−sin b ; cos b)](img/formules-addition-rotations.svg)

::: facile
Une rotation fait tourner les vecteurs.
Elle garde les sommes de vecteurs.
On fait tourner les 2 vecteurs de base.
On en déduit l'image de tous les autres vecteurs.
C'est comme ça qu'on trouve la formule.
:::

## Deux vibrations font une seule vibration

<!-- zone-niveau deux-vibrations-une-seule : Seconde → Terminale -->
::: niveau Seconde
La deuxième utilité des formules est moins visible et plus importante en mécanique. Une vibration régulière ressemble à l'ombre d'un point qui tourne à vitesse constante sur un cercle de rayon $A$. Sur l'axe horizontal, l'ombre fait des allers-retours entre $-A$ et $A$. Le nombre $A$ est l'**amplitude** de la vibration.

Quand **deux** sources vibrent au même rythme, le capteur mesure leur somme : **encore une seule** vibration régulière, décalée dans le temps (le **déphasage**). Son amplitude n'est pas toujours la somme des deux. Par exemple, 3 µm et 4 µm décalés d'un quart de tour donnent 5 µm, l'hypoténuse du triangle rectangle de côtés 3 et 4.
:::

::: niveau Première
La deuxième utilité des formules est moins visible et plus importante en mécanique. Dans une vibration régulière, le déplacement à l'instant $t$ vaut par exemple $A\cos(\omega t)$. C'est l'abscisse d'un point qui tourne sur un cercle de rayon $A$, à la vitesse angulaire $\omega$ (la **pulsation**, en rad/s). Le nombre $A$ est l'**amplitude**.

Quand **deux** sources vibrent à la même pulsation sur la même machine, le capteur mesure leur somme, par exemple $3\cos(\omega t) + 4\sin(\omega t)$ en µm. Les formules d'addition montrent que c'est **encore une seule** vibration, avec une nouvelle amplitude et un décalage dans le temps, le **déphasage**. Ici l'amplitude vaut 5 µm, pas 7.
:::

::: niveau Terminale
La deuxième utilité des formules est moins visible et plus importante en mécanique. Une vibration régulière s'écrit $A\cos(\omega t)$ ou $B\sin(\omega t)$ : une sinusoïde d'amplitude $A$ ou $B$ et de pulsation $\omega$.

Quand **deux** sources vibrent à la même fréquence sur la même machine, le capteur mesure leur somme. Les formules d'addition montrent que cette somme est **encore une seule sinusoïde**, avec une nouvelle amplitude et un décalage dans le temps, le **déphasage**. Et la nouvelle amplitude n'est pas, en général, la somme des deux.
:::

> **À retenir** : $\cos(a + b)$ n'est **pas** $\cos a + \cos b$. Les angles s'additionnent, les cosinus non : il faut la formule, qui mélange les cos et les sin des deux angles.

::: facile
Une **vibration** régulière a la forme d'une vague.
Sur une machine, 2 pièces vibrent à la même vitesse.
Le capteur mesure la somme des 2 vibrations.
Cette somme est encore **1 seule** vague.
Cette vague a une nouvelle hauteur.
Elle a aussi un petit **décalage** dans le temps.
:::

# Les formules

## Addition : la démonstration en une ligne

On applique la rotation d'angle $b$ au vecteur $\cos a\,\vec{\imath} + \sin a\,\vec{\jmath}$, en remplaçant chaque vecteur de base par son image :

$$\cos a \begin{pmatrix} \cos b \\ \sin b \end{pmatrix} + \sin a \begin{pmatrix} -\sin b \\ \cos b \end{pmatrix} = \begin{pmatrix} \cos a \cos b - \sin a \sin b \\ \cos a \sin b + \sin a \cos b \end{pmatrix}$$

Ce point est aussi $(\cos(a + b) \,; \sin(a + b))$. On lit la première coordonnée :

$$\cos(a + b) = \cos a \cos b - \sin a \sin b$$

La deuxième coordonnée donne le sinus :

$$\sin(a + b) = \sin a \cos b + \cos a \sin b$$

- $a$ et $b$ : deux angles quelconques, en radians ou en degrés ;
- $\cos a$ et $\sin a$ : l'abscisse et l'ordonnée du point qui a tourné de $a$.

Par exemple, $120° = 90° + 30°$. Comme $\cos 90° = 0$ et $\sin 90° = 1$, on trouve $\cos 120° = 0 - \sin 30° = -0{,}5$.

Le signe **moins** dans le cosinus vient du vecteur $(-\sin b \,; \cos b)$ : en tournant, le vecteur $\vec{\jmath}$ part vers la gauche.

![1. Sur le cercle de rayon 1, a = 30° puis b = 45° : le point de a + b = 75° a pour abscisse cos 75° ≈ 0,6124 − 0,3536 ≈ 0,259. 2. cos² a oscille entre 0 et 1 autour de ½ et coïncide avec (1 + cos 2a)/2. 3. 3 cos ωt + 4 sin ωt : flèches 3 et 4 bout à bout, résultante R = 5 à φ ≈ 53,1°](img/formules-addition-formules.svg)

**Ce que cela représente.**

- **Données.** Panneau 1 du dessin, cercle de rayon 1. La flèche bleue fait l'angle $a = 30°$. On tourne encore de $b = 45°$ (arc violet) : la flèche orange arrive à $75°$.
- **Méthode.** $75° = 30° + 45°$ : le cosinus de $75°$, abscisse du pied de la flèche orange, se calcule par la formule d'addition, sans rapporteur.
- **Résultat.** On obtient :

  $$\cos 75° = \cos 30° \cos 45° - \sin 30° \sin 45° \approx 0{,}6124 - 0{,}3536 \approx 0{,}259$$

- **Interprétation.** $0{,}259 < \cos 30° \approx 0{,}866$ : le point a reculé vers l'axe vertical. C'est le « moins » de la formule qui le fait reculer.

::: demonstration Les formules d'addition par le produit scalaire

**Données.** Deux réels $a$ et $b$ ; sur le cercle trigonométrique de centre $O$, le point $A$ à l'angle $a$ et le point $B$ à l'angle $-b$.

**On cherche.** $\cos(a + b)$, puis $\sin(a + b)$.

**Raisonnement.** Démonstration directe : on calcule de deux façons le produit scalaire de $\overrightarrow{OA}$ et $\overrightarrow{OB}$. C'est un autre chemin que la rotation, avec le même résultat.

**Étape 1, le cosinus de la somme.**

:::: calcul Deux écritures du même produit scalaire
- [3] De $B$ à $A$, on tourne de $a - (-b) = a + b$. Les deux vecteurs ont pour longueur 1, donc :

  $$\overrightarrow{OA} \cdot \overrightarrow{OB} = \cos(a + b)$$

- [4] Les coordonnées de $A$ sont $\cos a$ et $\sin a$. Celles de $B$ sont $\cos(-b) = \cos b$ et $\sin(-b) = -\sin b$.
- [3] Avec les coordonnées, le même produit scalaire vaut :

  $$\overrightarrow{OA} \cdot \overrightarrow{OB} = \cos a\cos b + \sin a \times (-\sin b)$$

- [1] Les deux écritures sont égales :

  $$\cos(a + b) = \cos a\cos b - \sin a\sin b$$

::::

**Étape 2, le sinus de la somme.**

:::: calcul Du cosinus au sinus
- [3] Le sinus d'un angle est le cosinus de son complément à $\dfrac{\pi}{2}$ :

  $$\sin(a + b) = \cos\left(\left(\frac{\pi}{2} - a\right) + (-b)\right)$$

- [3] On applique la formule de l'étape 1 à $\dfrac{\pi}{2} - a$ et $-b$ :

  $$\sin(a + b) = \cos\left(\frac{\pi}{2} - a\right)\cos(-b) - \sin\left(\frac{\pi}{2} - a\right)\sin(-b)$$

- [4] On remplace : le cosinus du complément de $a$ est $\sin a$, son sinus est $\cos a$, et $\sin(-b) = -\sin b$.
- [1] On obtient :

  $$\sin(a + b) = \sin a\cos b + \cos a\sin b$$

::::

**Conclusion.** Les deux formules d'addition sont vraies pour tous les réels $a$ et $b$ ; un cosinus et un sinus n'ont pas d'unité.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 10](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf)

:::

## Soustraction

Tourner de $-b$, c'est tourner de $b$ dans l'autre sens. Comme $\cos(-b) = \cos b$ et $\sin(-b) = -\sin b$, il suffit de changer le signe des termes qui contiennent $\sin b$ :

$$\cos(a - b) = \cos a \cos b + \sin a \sin b$$

Le sinus de la différence change de la même façon :

$$\sin(a - b) = \sin a \cos b - \cos a \sin b$$

Par exemple, avec $a = 90°$, on retrouve deux résultats connus : $\cos(90° - b) = \sin b$ et $\sin(90° - b) = \cos b$.

::: demonstration Les formules de soustraction

**Données.** Les formules d'addition, vraies pour tous les réels ; deux réels $a$ et $b$.

**On cherche.** $\cos(a - b)$ et $\sin(a - b)$.

**Raisonnement.** Démonstration directe : une différence est la somme avec l'opposé.

**Étape unique, remplacer $b$ par $-b$.**

:::: calcul La différence écrite comme une somme
- [3] On écrit $a - b = a + (-b)$ et on applique la formule d'addition du cosinus :

  $$\cos(a - b) = \cos a\cos(-b) - \sin a\sin(-b)$$

- [4] Les symétries du cercle donnent $\cos(-b) = \cos b$ et $\sin(-b) = -\sin b$ :

  $$\cos(a - b) = \cos a\cos b + \sin a\sin b$$

- [3] On fait de même avec le sinus :

  $$\sin(a - b) = \sin a\cos(-b) + \cos a\sin(-b)$$

- [1] On remplace encore :

  $$\sin(a - b) = \sin a\cos b - \cos a\sin b$$

::::

**Conclusion.** Passer de la somme à la différence change seulement le signe du terme qui contient $\sin b$. Les valeurs restent sans unité.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 10](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf)

:::

## Duplication

Avec $b = a$, on tourne deux fois du même angle. Les formules d'addition donnent :

$$\sin 2a = 2 \sin a \cos a$$

Et pour le cosinus :

$$\cos 2a = \cos^2 a - \sin^2 a$$

Par exemple, avec $a = 30°$ : $\cos 60° = 0{,}75 - 0{,}25 = 0{,}5$.

Comme $\cos^2 a + \sin^2 a = 1$ (relation vue en Première sur le cercle trigonométrique), on peut remplacer l'un des deux carrés par l'autre, ce qui donne deux autres écritures utiles :

$$\cos 2a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$$

En les retournant, on obtient la **linéarisation**, qui remplace un carré par un cosinus simple :

$$\cos^2 a = \frac{1 + \cos 2a}{2}$$

**Ce que cela représente.**

- **Données.** Panneau 2 du dessin : la courbe bleue $\cos^2 a$, la courbe orange en pointillés $\dfrac{1 + \cos 2a}{2}$ et la ligne verte $y = \dfrac{1}{2}$.
- **Méthode.** Un carré est positif : $0 \leq \cos^2 a \leq 1$ ; la courbe oscille deux fois par tour autour de $\dfrac{1}{2}$.
- **Résultat.** La courbe orange se pose exactement sur la bleue : $\cos^2 a = \dfrac{1 + \cos 2a}{2}$, la même fonction écrite sans carré.
- **Interprétation.** La valeur moyenne, $\dfrac{1}{2}$, se lit directement : c'est elle qui donne la puissance moyenne d'un signal.

::: demonstration De l'addition à la duplication, puis à la linéarisation

**Données.** Les formules d'addition et la relation $\cos^2 a + \sin^2 a = 1$ ; un réel $a$.

**On cherche.** $\sin 2a$, les trois écritures de $\cos 2a$, puis $\cos^2 a$ sans carré.

**Raisonnement.** Démonstration directe : on prend deux angles égaux dans les formules d'addition.

**Étape 1, la duplication.**

:::: calcul Deux angles égaux
- [3] On écrit $2a = a + a$ dans la formule du sinus :

  $$\sin 2a = \sin a\cos a + \cos a\sin a$$

- [4] Les deux termes sont égaux :

  $$\sin 2a = 2\sin a\cos a$$

- [1] La formule du cosinus donne de même :

  $$\cos 2a = \cos^2 a - \sin^2 a$$

::::

**Étape 2, les autres écritures du cosinus.**

:::: calcul Remplacer un carré par l'autre
- [3] On remplace $\sin^2 a$ par $1 - \cos^2 a$ :

  $$\cos 2a = \cos^2 a - (1 - \cos^2 a)$$

- [4] On enlève les parenthèses et on regroupe :

  $$\cos 2a = 2\cos^2 a - 1$$

- [3] On remplace plutôt $\cos^2 a$ par $1 - \sin^2 a$ :

  $$\cos 2a = 1 - 2\sin^2 a$$

- [4] On ajoute 1 aux deux membres de $\cos 2a = 2\cos^2 a - 1$ :

  $$1 + \cos 2a = 2\cos^2 a$$

- [1] On divise par 2 :

  $$\cos^2 a = \frac{1 + \cos 2a}{2}$$

::::

**Conclusion.** Les formules de duplication et de linéarisation sont vraies pour tout réel $a$ ; elles relient des nombres sans unité.

**Source.** [Jérôme Germoni, *Fonctions trigonométriques*, université Lyon 1, 2011, proposition 1, formules d'addition](https://licence-math.univ-lyon1.fr/lib/exe/fetch.php?media=pmi%3Aalgebre_trigonometrie.pdf) pour les formules de départ. [Programme de physique-chimie et mathématiques de terminale STI2D, Éduscol, 2019, partie « Nombres complexes »](https://eduscol.education.gouv.fr/sites/default/files/document/spe261annexe1158935pdf-84513.pdf) pour l'énoncé de la duplication et de la linéarisation.

:::

## Somme de deux sinusoïdes de même pulsation

On veut écrire $A\cos(\omega t) + B\sin(\omega t)$ comme une seule sinusoïde $R\cos(\omega t - \varphi)$. On développe la forme cherchée avec la formule de $\cos(a - b)$ :

$$R\cos(\omega t - \varphi) = R\cos\varphi\,\cos(\omega t) + R\sin\varphi\,\sin(\omega t)$$

Pour que ce soit égal à $A\cos(\omega t) + B\sin(\omega t)$ à chaque instant, il faut les mêmes coefficients devant $\cos(\omega t)$ et devant $\sin(\omega t)$ :

$$R\cos\varphi = A \qquad R\sin\varphi = B$$

Ce sont les coordonnées d'un point à la distance $R$ de l'origine, dans la direction $\varphi$. D'après le théorème de Pythagore :

$$R = \sqrt{A^2 + B^2}$$

Le nombre $R$ est l'**amplitude** de la somme. L'angle $\varphi$, son **déphasage**, se trouve avec son cosinus et son sinus :

$$\cos\varphi = \frac{A}{R} \qquad \sin\varphi = \frac{B}{R}$$

Image à garder : chaque vibration est une **flèche** (longueur = amplitude, direction = phase), et la somme des vibrations est la somme des flèches. On appelle cela la représentation de **Fresnel**.

**Ce que cela représente.**

- **Données.** Panneau 3 du dessin : la vibration $3\cos(\omega t) + 4\sin(\omega t)$ ; la flèche bleue $A = 3$ est horizontale, la flèche violette $B = 4$ part de son bout, vers le haut.
- **Méthode.** La flèche orange, de l'origine au bout de la violette, est la vibration totale : l'hypoténuse d'un triangle rectangle, donc $R^2 = A^2 + B^2$.
- **Résultat.** On obtient :

  $$R = \sqrt{3^2 + 4^2} = \sqrt{25} = 5 \qquad \cos\varphi = \frac{3}{5} = 0{,}6 \qquad \sin\varphi = \frac{4}{5} = 0{,}8 \qquad \varphi \approx 53{,}1°$$

- **Interprétation.** Deux vibrations d'amplitude 3 et 4 ne font pas 7, mais 5 : elles ne culminent pas au même instant.

| Formule | Ce qu'elle fait | Exemple à l'atelier |
|---|---|---|
| addition | valeurs exactes d'angles composés (15°, 75°…) | tourner une pièce ou un perçage |
| duplication | passer de l'angle $a$ à $2a$ | levée d'une came |
| linéarisation | supprimer un carré | puissance moyenne d'un signal |
| somme de sinusoïdes | deux vibrations → une seule | amplitude réelle d'une machine |

En Terminale, ces formules sont au programme de l'option **mathématiques expertes** et de la voie **STI2D** ; elles ne font pas partie de la spécialité seule. Elles reviennent au BUT avec les fonctions trigonométriques (fiche F111) et les vibrations.

::: demonstration Une seule sinusoïde pour en remplacer deux

**Données.** $A$ et $B$, deux réels qui ne sont pas tous les deux nuls ; une pulsation $\omega$.

**On cherche.** $R > 0$ et $\varphi$ tels que $A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)$ à chaque instant $t$.

**Raisonnement.** Démonstration directe : on met $R$ en facteur, on place un point sur le cercle trigonométrique, puis on reconnaît une formule de soustraction.

**Étape 1, un point sur le cercle.** On pose $R = \sqrt{A^2 + B^2}$, qui est strictement positif.

:::: calcul Les coordonnées A/R et B/R
- [3] On calcule la somme des carrés des deux quotients :

  $$\left(\frac{A}{R}\right)^2 + \left(\frac{B}{R}\right)^2 = \frac{A^2 + B^2}{R^2}$$

- [4] Par définition, $R^2 = A^2 + B^2$, donc cette somme vaut 1.
- [1] Le point de coordonnées $\dfrac{A}{R}$ et $\dfrac{B}{R}$ est sur le cercle trigonométrique. Il a donc un angle $\varphi$ :

  $$\cos\varphi = \frac{A}{R} \qquad \sin\varphi = \frac{B}{R}$$

::::

**Étape 2, reconnaître la formule de soustraction.**

:::: calcul De deux termes à un seul
- [3] On remplace $A$ par $R\cos\varphi$ et $B$ par $R\sin\varphi$ :

  $$A\cos(\omega t) + B\sin(\omega t) = R\cos\varphi\cos(\omega t) + R\sin\varphi\sin(\omega t)$$

- [4] On met $R$ en facteur :

  $$R\left(\cos(\omega t)\cos\varphi + \sin(\omega t)\sin\varphi\right)$$

- [1] La parenthèse est $\cos(\omega t - \varphi)$ :

  $$A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)$$

::::

**Conclusion.** La somme est une sinusoïde de même pulsation, d'amplitude $R = \sqrt{A^2 + B^2}$. L'amplitude a l'unité de $A$ et de $B$, par exemple le micromètre ; $\varphi$ est un angle.

**Source.** [Jérôme Germoni, *Fonctions trigonométriques*, université Lyon 1, 2011, proposition 1 et théorème 2](https://licence-math.univ-lyon1.fr/lib/exe/fetch.php?media=pmi%3Aalgebre_trigonometrie.pdf) pour les deux résultats utilisés. [Programme de physique-chimie et mathématiques de terminale STI2D, Éduscol, 2019, partie « Nombres complexes »](https://eduscol.education.gouv.fr/sites/default/files/document/spe261annexe1158935pdf-84513.pdf), qui demande cette transformation.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$, $b$ | deux angles, en radians ou en degrés | l'angle de départ d'un trou et l'angle dont on tourne la pièce |
| $\omega$ | pulsation, en rad/s | $\omega = 2\pi N / 60$ pour une broche à $N$ tr/min |
| $A$, $B$ | coefficients du cosinus et du sinus | deux vibrations, en µm |
| $R$ | amplitude de la somme, positive | vibration mesurée par le capteur, en µm |
| $\varphi$ | déphasage, un angle | retard de la vibration sur le repère de l'arbre |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Cercle trigo<br/>(1ère)"] --> N["Formules<br/>d'addition (Tle)"]
    N --> E1["Complexes (Tle)<br/>eⁱᵃ · eⁱᵇ = eⁱ⁽ᵃ⁺ᵇ⁾"]
    N --> E2["Vibrations (BUT)<br/>sinusoïdes"]
    E1 --> E3["Rotations (fil 2)<br/>matrices R(a)"]
```

Le cercle trigonométrique donnait la position d'**un** point tournant. Les formules d'addition enchaînent **deux** rotations. Le calcul par la rotation, au début des formules, n'est rien d'autre que le produit de deux matrices de rotation, $R(a)\,R(b) = R(a + b)$ ([matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md), fil 2), lu case par case.

Le maillon suivant, les [nombres complexes](nombres-complexes.md), fait encore mieux. Il code un point tournant par un seul nombre $e^{ia}$ : enchaîner deux rotations devient une simple multiplication, $e^{ia} \cdot e^{ib} = e^{i(a + b)}$. Les formules d'addition y sont cachées : on peut les retrouver en une ligne de calcul.

# Exemple travaillé

**Valeur exacte de $\cos 15°$**, sans calculatrice.

**Étape 1, décomposer.** On cherche deux angles dont on connaît les valeurs exactes et dont la somme ou la différence vaut 15° : $15° = 45° - 30°$.

**Étape 2, choisir la formule.** C'est une différence, on prend $\cos(a - b) = \cos a \cos b + \sin a \sin b$ avec $a = 45°$ et $b = 30°$.

**Étape 3, remplacer.** Avec $\cos 45° = \sin 45° = \frac{\sqrt{2}}{2}$, $\cos 30° = \frac{\sqrt{3}}{2}$ et $\sin 30° = \frac{1}{2}$ :

$$\cos 15° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

On multiplie les fractions, puis on les ajoute :

$$\cos 15° = \frac{\sqrt{6}}{4} + \frac{\sqrt{2}}{4} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

**Étape 4, vérifier** à la calculatrice (en degrés) :

$$\frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}9659$$

et $\cos 15° \approx 0{,}9659$ ✓. Contrôle de bon sens : 15° est un petit angle, son cosinus doit être proche de 1.

![1. Sur le cercle trigonométrique, les rayons à 45°, 30° et 15° ; l'angle de 15° est l'écart entre 45° et 30°, et son point a pour abscisse ≈ 0,966. 2. La courbe de cos de 0 à 90°, avec cos 15° ≈ 0,966, cos 30° ≈ 0,866 et cos 45° ≈ 0,707 ; la barre grise montre cos 45° − cos 30° ≈ −0,159](img/formules-addition-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Le rayon vert fait un angle de 15°. C'est l'écart, marqué en violet, entre le rayon bleu (45°) et le rayon orange (30°). Son point est presque sur l'axe horizontal : $\cos 15° \approx 0{,}966$.
- **Panneau 2.** La courbe exacte de $\cos$ entre 0 et 90° donne les trois valeurs :

  $$\cos 15° \approx 0{,}966 \qquad \cos 30° = \frac{\sqrt{3}}{2} \approx 0{,}866 \qquad \cos 45° = \frac{\sqrt{2}}{2} \approx 0{,}707$$

- **Barre grise.** La « formule » fausse donnerait :

  $$\cos 45° - \cos 30° \approx 0{,}707 - 0{,}866 \approx -0{,}159$$

- **Interprétation.** Ce nombre est **négatif**, alors que la courbe reste au-dessus de l'axe avant 90°. On ne soustrait pas les cosinus : il faut la formule complète.

# Pièges classiques

> **Piège classique** : ajouter les cosinus.
>
> - **Copie fautive.** « $\cos(a + b) = \cos a + \cos b$. »
> - **Diagnostic.** On teste avec $a = b = 0$ : $\cos 0 = 1$, mais $\cos 0 + \cos 0 = 2$. Une formule qui échoue sur un cas simple est fausse.
> - **Correction.** On écrit $\cos(a + b) = \cos a \cos b - \sin a \sin b$.

> **Piège n°2** : se tromper de signe.
>
> - **Copie fautive.** « $\cos(a + b) = \cos a \cos b + \sin a \sin b$. »
> - **Diagnostic.** Avec $a = b = 45°$, cette copie donne $\cos 90° = 0{,}5 + 0{,}5 = 1$. Or $\cos 90° = 0$.
> - **Correction.** Le signe est **moins** dans $\cos(a + b)$ et **plus** dans $\sin(a + b)$.

> **Piège n°3** : doubler le sinus en doublant l'angle.
>
> - **Copie fautive.** « $\sin 60° = 2 \sin 30° = 1$. »
> - **Diagnostic.** Seul $\sin 90°$ vaut 1 entre 0° et 90°, et $\sin 60° \approx 0{,}87$. Le sinus ne double à peu près que pour de tout petits angles.
> - **Correction.** On écrit $\sin 2a = 2 \sin a \cos a$ : ici, $2 \times 0{,}5 \times 0{,}866 \approx 0{,}87$.

> **Piège n°4** : additionner les amplitudes de deux vibrations.
>
> - **Copie fautive.** « $3\cos(\omega t) + 4\sin(\omega t)$ a pour amplitude 7. »
> - **Diagnostic.** Les deux vibrations ne sont pas maximales au même instant. Les amplitudes s'ajoutent seulement quand elles sont en phase.
> - **Correction.** On dessine les deux flèches bout à bout : l'amplitude vaut $\sqrt{3^2 + 4^2} = 5$.

> **Piège n°5** : réunir deux vibrations de pulsations différentes.
>
> - **Copie fautive.** « $3\cos(100t) + 4\sin(110t)$ a pour amplitude 5. »
> - **Diagnostic.** Les deux flèches ne tournent pas à la même vitesse. L'angle entre elles change sans cesse, et l'amplitude aussi : c'est un battement.
> - **Correction.** La formule $R\cos(\omega t - \varphi)$ demande la **même** pulsation $\omega$ dans les deux termes.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les deux angles d'une équerre 3-4-5

**Difficulté : 1/5**

Une équerre de traçage a la forme d'un triangle rectangle de côtés 30, 40 et 50 cm. Ses deux angles aigus $a$ et $b$ vérifient :

- $\cos a = 0{,}6$ et $\sin a = 0{,}8$ ;
- $\cos b = 0{,}8$ et $\sin b = 0{,}6$.

Calculer $\cos(a + b)$ et $\sin(a + b)$. Que vaut $a + b$ ?

**Solution**

1. **Cosinus de la somme.** On applique $\cos(a + b) = \cos a \cos b - \sin a \sin b$ :

   $$\cos(a + b) = 0{,}6 \times 0{,}8 - 0{,}8 \times 0{,}6 = 0{,}48 - 0{,}48 = 0$$

2. **Sinus de la somme.** On applique $\sin(a + b) = \sin a \cos b + \cos a \sin b$ :

   $$\sin(a + b) = 0{,}8 \times 0{,}8 + 0{,}6 \times 0{,}6 = 0{,}64 + 0{,}36 = 1$$

3. **L'angle.** Le point de coordonnées $(0 ; 1)$ correspond à 90° : $a + b = 90°$, comme dans tout triangle rectangle.

::: demonstration

**Données.** $\cos a = 0{,}6$, $\sin a = 0{,}8$, $\cos b = 0{,}8$, $\sin b = 0{,}6$ ; $a$ et $b$ sont aigus.

**On cherche.** $\cos(a + b)$, $\sin(a + b)$, puis $a + b$.

**Raisonnement.** Démonstration directe : les formules d'addition, puis la lecture du point sur le cercle trigonométrique.

**Étape 1, les formules.** Ici, les deux angles s'échangent leur cosinus et leur sinus : $\cos b = \sin a$ et $\sin b = \cos a$.

:::: calcul Cosinus et sinus de la somme
- [3] La formule d'addition du cosinus s'écrit :

  $$\cos(a + b) = \cos a\cos b - \sin a\sin b$$

- [4] On remplace $\cos b$ par $\sin a$ et $\sin b$ par $\cos a$ ; les deux produits sont égaux :

  $$\cos(a + b) = \cos a\sin a - \sin a\cos a$$

- [3] La formule du sinus s'écrit :

  $$\sin(a + b) = \sin a\cos b + \cos a\sin b$$

- [1] Le même remplacement donne :

  $$\sin(a + b) = \sin^2 a + \cos^2 a$$

::::

**Étape 2, les valeurs.** On remplace par les nombres de l'énoncé. Pour le cosinus :

$$0{,}6 \times 0{,}8 - 0{,}8 \times 0{,}6 = 0{,}48 - 0{,}48 = 0$$

Pour le sinus :

$$0{,}8 \times 0{,}8 + 0{,}6 \times 0{,}6 = 0{,}64 + 0{,}36 = 1$$

**Étape 3, l'angle.** $a$ et $b$ sont aigus, donc leur somme est entre 0° et 180°. Sur cet intervalle, le seul angle de cosinus 0 et de sinus 1 est 90°.

**Conclusion.** $\cos(a + b) = 0$ et $\sin(a + b) = 1$, donc $a + b = 90°$.

:::

```python run
from math import acos, degrees

COS_A, SIN_A = 0.6, 0.8
COS_B, SIN_B = 0.8, 0.6


def fr(value):
    return f"{value:g}".replace(".", ",")

cos_sum = COS_A * COS_B - SIN_A * SIN_B
sin_sum = SIN_A * COS_B + COS_A * SIN_B
angle_sum = degrees(acos(COS_A)) + degrees(acos(COS_B))
print(f"cos(a + b) = {fr(round(cos_sum, 10))}")
print(f"sin(a + b) = {fr(round(sin_sum, 10))}")
print(f"a + b = {angle_sum:.0f}°")
```

![Exercice 1 : cercle trigonométrique ; le point M de l'angle a, avec cos a = 0,6 et sin a = 0,8 (a ≈ 53,1°) ; en tournant encore de b, avec cos b = 0,8 et sin b = 0,6 (b ≈ 36,9°), on arrive au point (0 ; 1) : cos(a + b) = 0 et sin(a + b) = 1, donc a + b = 90°](img/formules-addition-equerre.svg)

**Sur le graphe.**

- **Flèche bleue.** Le point $M(0{,}6 ; 0{,}8)$ de l'angle $a$, environ 53,1°.
- **Arc orange.** La rotation supplémentaire de $b$, environ 36,9°.
- **Flèche violette.** On arrive au point $(0 ; 1)$, à 90° : c'est ce que donnent les formules d'addition.
- **Interprétation.** Les formules retrouvent sans calculatrice que les deux angles aigus d'un triangle rectangle sont complémentaires.

## Exercice 2 — Valeurs exactes

**Difficulté : 2/5**

Calculer les valeurs exactes de $\sin 75°$ et $\cos 75°$.

**Solution**

On décompose : $75° = 45° + 30°$, une somme, donc on prend les formules d'addition.

1. **Sinus.** On applique $\sin(a + b) = \sin a \cos b + \cos a \sin b$ :

   $$\sin 75° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

   On multiplie les fractions : elles ont le même dénominateur, 4.

   $$\sin 75° = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}966$$

2. **Cosinus.** On applique $\cos(a + b) = \cos a \cos b - \sin a \sin b$ :

   $$\cos 75° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} - \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

   Les produits sont les mêmes, avec un signe moins entre les deux :

   $$\cos 75° = \frac{\sqrt{6} - \sqrt{2}}{4} \approx 0{,}259$$

::: demonstration

**Données.** $\cos 45° = \sin 45° = \frac{\sqrt{2}}{2}$ ; $\cos 30° = \frac{\sqrt{3}}{2}$ ; $\sin 30° = \frac{1}{2}$.

**On cherche.** Les valeurs exactes de $\sin 75°$ et $\cos 75°$.

**Raisonnement.** Démonstration directe : on décompose 75° en 45° + 30°, puis on applique les formules d'addition.

**Étape 1, décomposer l'angle.** $75° = 45° + 30°$, somme de deux angles dont on connaît les valeurs exactes.

**Étape 2, le sinus.**

:::: calcul Valeur exacte du sinus de 75°
- [3] La formule d'addition $\sin(a + b) = \sin a\cos b + \cos a\sin b$ donne :

  $$\sin 75° = \sin 45° \cos 30° + \cos 45° \sin 30°$$

- [3] On remplace par les valeurs remarquables :

  $$\sin 75° = \frac{\sqrt{2}}{2} \times \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \times \frac{1}{2}$$

- [4] On multiplie les fractions : $\sqrt{2} \times \sqrt{3} = \sqrt{6}$ et $2 \times 2 = 4$.
- [1] Les deux fractions ont le même dénominateur :

  $$\sin 75° = \frac{\sqrt{6} + \sqrt{2}}{4}$$

::::

**Étape 3, le cosinus.**

:::: calcul Valeur exacte du cosinus de 75°
- [3] La formule $\cos(a + b) = \cos a\cos b - \sin a\sin b$ donne :

  $$\cos 75° = \cos 45° \cos 30° - \sin 45° \sin 30°$$

- [4] Les produits sont les mêmes que pour le sinus, avec un signe moins entre les deux :

  $$\cos 75° = \frac{\sqrt{6}}{4} - \frac{\sqrt{2}}{4}$$

- [1] On regroupe :

  $$\cos 75° = \frac{\sqrt{6} - \sqrt{2}}{4}$$

::::

**Conclusion.** Les valeurs exactes sont :

$$\sin 75° = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}966$$

et

$$\cos 75° = \frac{\sqrt{6} - \sqrt{2}}{4} \approx 0{,}259$$

:::

```python run
from math import sin, cos, sqrt, radians

ANGLE = radians(75)


def fr(value):
    return f"{value:.4f}".replace(".", ",")


exact_sine = (sqrt(6) + sqrt(2)) / 4
exact_cosine = (sqrt(6) - sqrt(2)) / 4
print(f"sin 75° = {fr(sin(ANGLE))} ; (√6 + √2)/4 = {fr(exact_sine)}")
print(f"cos 75° = {fr(cos(ANGLE))} ; (√6 − √2)/4 = {fr(exact_cosine)}")
```

On retrouve $\sin 75° = \cos 15°$ : deux angles **complémentaires** (leur somme fait 90°) échangent sinus et cosinus, car tourner de 90° échange les deux axes.

![Sur le cercle trigonométrique, le point à 75° a pour coordonnées ≈ (0,259 ; 0,966) et le point à 15° a pour coordonnées ≈ (0,966 ; 0,259) : ils sont symétriques par rapport à la diagonale y = x](img/formules-addition-graphe-ex1.svg)

**Sur le graphe.**

- **Point orange.** À 75° : $(\cos 75° \,;\, \sin 75°) \approx (0{,}259 \,;\, 0{,}966)$.
- **Point bleu.** À 15° : $(\cos 15° \,;\, \sin 15°) \approx (0{,}966 \,;\, 0{,}259)$, les mêmes nombres échangés.
- **Diagonale.** La droite $y = x$ est à 45°. Le point orange est 30° au-dessus ($75° - 45°$), le point bleu 30° en dessous ($45° - 15°$).
- **Interprétation.** Les deux points sont symétriques par rapport à la diagonale, qui échange abscisse et ordonnée, donc cosinus et sinus.

## Exercice 3 — Duplication

**Difficulté : 3/5**

Un angle aigu $a$ vérifie $\cos a = 0{,}8$. Calculer $\sin a$, $\sin 2a$ et $\cos 2a$.

**Solution**

1. **Sinus.** On utilise $\cos^2 a + \sin^2 a = 1$ :

   $$\sin^2 a = 1 - 0{,}8^2 = 1 - 0{,}64 = 0{,}36$$

   Deux valeurs sont possibles, $0{,}6$ et $-0{,}6$. L'angle est aigu (entre 0° et 90°), son sinus est positif : $\sin a = 0{,}6$.

2. **Sinus double.**

   $$\sin 2a = 2 \sin a \cos a = 2 \times 0{,}6 \times 0{,}8 = 0{,}96$$

3. **Cosinus double.**

   $$\cos 2a = \cos^2 a - \sin^2 a = 0{,}64 - 0{,}36 = 0{,}28$$

4. **Contrôle.** Le point $(\cos 2a \,; \sin 2a)$ doit être sur le cercle :

   $$0{,}28^2 + 0{,}96^2 = 0{,}0784 + 0{,}9216 = 1 \;✓$$

On remarque que $\sin 2a = 0{,}96$ n'est pas le double de $\sin a = 0{,}6$ : le sinus ne double pas quand l'angle double.

::: demonstration

**Données.** $a$ est un angle aigu et $\cos a = 0{,}8$.

**On cherche.** $\sin a$, $\sin 2a$ et $\cos 2a$.

**Raisonnement.** Démonstration directe : la relation $\cos^2 a + \sin^2 a = 1$ donne le sinus, puis les formules de duplication donnent $\sin 2a$ et $\cos 2a$.

**Étape 1, les formules.**

:::: calcul Tout exprimer avec cos a
- [3] Pour tout réel $a$, $\cos^2 a + \sin^2 a = 1$, donc :

  $$\sin^2 a = 1 - \cos^2 a$$

- [4] L'angle $a$ est aigu, donc son sinus est positif :

  $$\sin a = \sqrt{1 - \cos^2 a}$$

- [3] La formule de duplication du sinus :

  $$\sin 2a = 2\sin a\cos a$$

- [1] La formule de duplication du cosinus :

  $$\cos 2a = \cos^2 a - \sin^2 a$$

::::

**Étape 2, le sinus en nombres.** On remplace le cosinus par 0,8 :

$$\sqrt{1 - 0{,}64} = \sqrt{0{,}36} = 0{,}6$$

**Étape 3, l'angle double en nombres.** Le sinus :

$$2 \times 0{,}6 \times 0{,}8 = 0{,}96$$

Le cosinus :

$$0{,}64 - 0{,}36 = 0{,}28$$

**Conclusion.** $\sin a = 0{,}6$, $\sin 2a = 0{,}96$ et $\cos 2a = 0{,}28$.

:::

```python run
from math import acos, sin, cos

angle = acos(0.8)  # radians, the acute angle whose cosine is 0.8
print(f"sin a = {sin(angle):.2f}".replace(".", ","))
print(f"sin 2a = {sin(2 * angle):.2f}".replace(".", ","))
print(f"cos 2a = {cos(2 * angle):.2f}".replace(".", ","))
```

![Sur le cercle trigonométrique, l'angle a d'environ 36,9° a pour point (0,8 ; 0,6) ; l'angle 2a d'environ 73,7° a pour point (0,28 ; 0,96)](img/formules-addition-graphe-ex2.svg)

**Sur le graphe.**

- **Angle $a$.** La calculatrice donne, à partir de $\cos a = 0{,}8$ : $a \approx 36{,}9°$, donc $2a \approx 73{,}7°$.
- **Point bleu.** À l'angle $a$ : $(0{,}8 \,;\, 0{,}6)$.
- **Point orange.** À l'angle $2a$ : $(0{,}28 \,;\, 0{,}96)$, les valeurs calculées.
- **Interprétation.** Quand l'angle double, le point monte le long du cercle, mais son ordonnée ne dépasse jamais 1. Elle passe de 0,6 à 0,96, et non à $2 \times 0{,}6 = 1{,}2$.

## Exercice 4 — Levée d'une came excentrique

**Difficulté : 3/5**

Une came excentrique (un disque monté hors de son centre) soulève un poussoir. Le poussoir est à plat sur la came. Quand l'arbre tourne de $\theta$, sa levée (la hauteur dont il monte) vaut, en millimètres :

$$h(\theta) = 10\,(1 - \cos\theta)$$

1. Avec la formule de duplication, montrer que $h(\theta) = 20\sin^2\left(\frac{\theta}{2}\right)$.
2. Calculer la levée à 60°, sans calculatrice.
3. Pour quel angle $\theta$, entre 0° et 180°, la levée atteint-elle 15 mm ?

**Solution**

1. **Autre écriture.** La duplication donne $\cos 2x = 1 - 2\sin^2 x$. On l'applique à $x = \theta / 2$, puis on multiplie par 10 :

   $$h(\theta) = 10 \times 2\sin^2\left(\frac{\theta}{2}\right) = 20\sin^2\left(\frac{\theta}{2}\right)$$

2. **À 60°.** $\sin 30° = 0{,}5$, donc $h = 20 \times 0{,}25 = 5$ mm.
3. **Levée de 15 mm.** On divise 15 par 20 : le carré de $\sin(\theta / 2)$ vaut 0,75. L'angle $\theta / 2$ est entre 0° et 90°, son sinus est positif et vaut $\sqrt{3} / 2$. Donc $\theta / 2 = 60°$ et $\theta = 120°$.

::: demonstration

**Données.** $h(\theta) = e\,(1 - \cos\theta)$, avec $e = 10$ mm ; $\theta$ entre 0° et 180° pour la question 3.

**On cherche.** Une écriture de $h$ avec un carré de sinus, $h(60°)$, puis l'angle où la levée vaut 15 mm.

**Raisonnement.** Démonstration directe : la formule de duplication $\cos 2x = 1 - 2\sin^2 x$, puis une équation en $\sin\frac{\theta}{2}$.

**Étape 1, la levée avec un carré.**

:::: calcul De 1 − cos θ à un carré de sinus
- [3] Pour tout réel $x$, la formule de duplication donne :

  $$\cos 2x = 1 - 2\sin^2 x$$

- [4] On l'applique à $x = \dfrac{\theta}{2}$, pour lequel $2x = \theta$, puis on isole $1 - \cos\theta$ :

  $$1 - \cos\theta = 2\sin^2\left(\frac{\theta}{2}\right)$$

- [1] On multiplie par $e$ :

  $$h(\theta) = 2e\sin^2\left(\frac{\theta}{2}\right)$$

::::

**Étape 2, l'angle d'une levée donnée.**

:::: calcul Isoler le sinus du demi-angle
- [3] On divise les deux membres par $2e$, qui n'est pas nul :

  $$\sin^2\left(\frac{\theta}{2}\right) = \frac{h}{2e}$$

- [4] L'angle $\dfrac{\theta}{2}$ est entre 0° et 90°, donc son sinus est positif.
- [1] On prend la racine carrée :

  $$\sin\left(\frac{\theta}{2}\right) = \sqrt{\frac{h}{2e}}$$

::::

**Étape 3, à 60°.** La moitié de 60° est 30°, de sinus 0,5 :

$$20 \times 0{,}5^2 = 20 \times 0{,}25 = 5 \text{ mm}$$

**Étape 4, la levée de 15 mm.** Le sinus du demi-angle vaut :

$$\sqrt{\frac{15}{20}} = \sqrt{0{,}75} = \frac{\sqrt{3}}{2}$$

Entre 0° et 90°, la seule solution est 60° pour le demi-angle, donc 120° pour $\theta$.

**Conclusion.** $h(\theta) = 20\sin^2(\theta / 2)$, en mm ; la levée vaut 5 mm à 60° et atteint 15 mm à $\theta = 120°$.

:::

```python run
from math import cos, sin, asin, sqrt, radians, degrees

ECCENTRICITY = 10   # mm, h = 10 (1 - cos θ)
TARGET = 15         # mm


def lift(theta_deg):
    return ECCENTRICITY * (1 - cos(radians(theta_deg)))


def fr(value):
    return f"{value:.2f}".replace(".", ",")

with_square = 2 * ECCENTRICITY * sin(radians(30)) ** 2
print(f"h(60°) = {fr(lift(60))} mm")
print(f"20 sin²(30°) = {fr(with_square)} mm")
theta = 2 * degrees(asin(sqrt(TARGET / (2 * ECCENTRICITY))))
print(f"levée de {TARGET} mm pour θ = {theta:.0f}°")
print(f"contrôle : h = {fr(lift(theta))} mm")
```

![Exercice 4 : levée h(θ) = 10(1 − cos θ) = 20 sin²(θ/2) d'une came excentrique d'excentricité 10 mm, en mm, pour θ de 0° à 360° ; 5 mm à 60°, 15 mm à 120°, 20 mm au maximum à 180°](img/formules-addition-came.svg)

**Sur le graphe.**

- **Courbe bleue.** La levée part de 0, monte jusqu'à 20 mm à 180°, puis redescend : un tour de came fait un aller-retour du poussoir.
- **Point orange.** 5 mm à 60° : le quart seulement de la levée maximale, pour le tiers de la montée.
- **Point violet.** 15 mm à 120°.
- **Interprétation.** La levée démarre lentement : c'est le carré du sinus, presque plat près de 0, qui évite un choc au départ du poussoir.

## Exercice 5 — Faire tourner une rainure dans un programme d'usinage

**Difficulté : 4/5**

Une rainure droite va de $A(40 ; 10)$ à $B(40 ; -10)$, en millimètres, dans le repère de la pièce. Sur une nouvelle version de la pièce, la rainure doit être tournée de 30° autour de l'origine $O$, dans le sens direct.

1. Un point $M$ est repéré par $OM = \rho$ et par l'angle $\alpha$ : $X = \rho\cos\alpha$ et $Y = \rho\sin\alpha$. Avec les formules d'addition, montrer que son image après une rotation d'angle $\beta$ a pour coordonnées $X' = X\cos\beta - Y\sin\beta$ et $Y' = X\sin\beta + Y\cos\beta$.
2. Calculer les coordonnées de $A'$ et $B'$, arrondies au centième.
3. Sur cette nouvelle version, le bord de la pièce est la droite $X = 40$ mm. L'axe de la rainure tournée reste-t-il dans la pièce ?

**Solution**

1. **Formules de rotation.** L'image $M'$ est à la même distance $\rho$, avec l'angle $\alpha + \beta$. La formule d'addition du cosinus donne $X' = \rho\cos\alpha\cos\beta - \rho\sin\alpha\sin\beta = X\cos\beta - Y\sin\beta$ ; celle du sinus donne $Y' = X\sin\beta + Y\cos\beta$.
2. **Images.** Avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ : $A'(29{,}64 ; 28{,}66)$ et $B'(39{,}64 ; 11{,}34)$.
3. **Bord de la pièce.** Le plus grand $X$ est celui de $B'$ : 39,64 mm, moins que 40 mm. L'axe de la rainure reste dans la pièce, à 0,36 mm du bord.

::: demonstration

**Données.** $A(40 ; 10)$, $B(40 ; -10)$ ; rotation de centre $O$ et d'angle $\beta = 30°$ ; bord de la pièce en $X = 40$ mm.

**On cherche.** Les formules de la rotation, les coordonnées de $A'$ et $B'$, puis la position par rapport au bord.

**Raisonnement.** Démonstration directe : coordonnées polaires, formules d'addition, puis application numérique.

**Étape 1, les formules de la rotation.** Un point à la distance $\rho$ de $O$, à l'angle $\alpha$, a pour coordonnées $X = \rho\cos\alpha$ et $Y = \rho\sin\alpha$.

:::: calcul Les coordonnées de l'image
- [3] La rotation conserve la distance à $O$ et ajoute $\beta$ à l'angle :

  $$X' = \rho\cos(\alpha + \beta)$$

- [3] D'après la formule d'addition :

  $$X' = \rho\cos\alpha\cos\beta - \rho\sin\alpha\sin\beta$$

- [4] On reconnaît $X = \rho\cos\alpha$ et $Y = \rho\sin\alpha$ :

  $$X' = X\cos\beta - Y\sin\beta$$

- [1] La formule d'addition du sinus donne de même :

  $$Y' = X\sin\beta + Y\cos\beta$$

::::

**Étape 2, le point $A'$.** Le cosinus de 30° vaut environ 0,866 et son sinus 0,5. L'abscisse :

$$40 \times 0{,}866 - 10 \times 0{,}5 \approx 29{,}64$$

L'ordonnée :

$$40 \times 0{,}5 + 10 \times 0{,}866 \approx 28{,}66$$

**Étape 3, le point $B'$.** Seul le signe de l'ordonnée de départ change. L'abscisse :

$$40 \times 0{,}866 + 10 \times 0{,}5 \approx 39{,}64$$

L'ordonnée :

$$40 \times 0{,}5 - 10 \times 0{,}866 \approx 11{,}34$$

**Étape 4, le contrôle.** Une rotation conserve les distances. $40^2 + 10^2 = 1\,700$ et $29{,}64^2 + 28{,}66^2 \approx 1\,700$ : la distance de $O$ au point, environ 41,23 mm, est bien conservée.

**Conclusion.** $A'(29{,}64 ; 28{,}66)$ et $B'(39{,}64 ; 11{,}34)$ ; le plus grand $X$ vaut 39,64 mm : l'axe reste sous le bord à 40 mm, à 0,36 mm.

:::

```python run
from math import cos, sin, radians, hypot

ANGLE = 30          # degrees, rotation of the slot
EDGE_X = 40         # mm, edge of the part
POINTS = {"A": (40, 10), "B": (40, -10)}


def fr(value):
    return f"{value:.2f}".replace(".", ",")


def rotate(x, y, beta):
    return (x * cos(beta) - y * sin(beta), x * sin(beta) + y * cos(beta))

beta = radians(ANGLE)
images = {name: rotate(x, y, beta) for name, (x, y) in POINTS.items()}
for name, (x, y) in images.items():
    print(f"{name}' ({fr(x)} ; {fr(y)})")
    print(f"distance à O : {fr(hypot(x, y))} mm")
largest_x = max(x for x, _ in images.values())
print(f"plus grand X : {fr(largest_x)} mm")
print("axe dans la pièce :", "oui" if largest_x < EDGE_X else "non")
print(f"marge : {fr(EDGE_X - largest_x)} mm")
```

![Exercice 5 : rainure AB d'extrémités A(40 ; 10) et B(40 ; −10), à l'échelle ; tournée de 30° autour de l'origine, elle devient A'B', avec A'(29,64 ; 28,66) et B'(39,64 ; 11,34) ; les distances à l'origine sont conservées (√1 700 ≈ 41,23 mm)](img/formules-addition-poche.svg)

**Sur le graphe.**

- **Rainure bleue.** La rainure d'origine, verticale, de $A$ à $B$.
- **Rainure orange.** Son image, tournée de 30° : elle penche vers la gauche.
- **Arc gris.** $A$, $B$, $A'$ et $B'$ sont sur le même cercle de centre $O$ et de rayon 41,23 mm : la rotation conserve les distances.
- **Interprétation.** $B'$ est à 0,36 mm de la droite $X = 40$. Le bout arrondi d'une rainure a pour rayon la moitié de sa largeur : au-delà de 0,72 mm de large, elle déborde. Il faut donc la déplacer.

## Exercice 6 — Deux vibrations sur une machine

**Difficulté : 4/5**

Sur le bâti d'une machine, deux sources vibrent à la même fréquence. Un balourd (une masse mal répartie sur un rotor) donne $x_1(t) = 3\cos(\omega t)$, en µm. Un moteur voisin donne $x_2(t) = 4\sin(\omega t)$, en µm. Un capteur posé sur le bâti mesure la vibration totale.

![1. Le bâti porte un rotor avec un balourd (x₁ = 3 cos ωt) et un moteur voisin (x₂ = 4 sin ωt) ; un capteur mesure la somme. 2. Les deux vibrations dans le temps, de 3 et 4 µm, et leur somme qui culmine à 5 µm. 3. Le triangle des amplitudes : 3 à l'horizontale, 4 à la verticale, 5 en hypoténuse, avec un angle φ ≈ 53,1°](img/formules-addition-vibrations.svg)

1. Écrire la vibration totale $x(t) = x_1(t) + x_2(t)$ sous la forme $R\cos(\omega t - \varphi)$.
2. Quelle est l'amplitude réelle mesurée par le capteur ? Pourquoi n'est-ce pas $3 + 4 = 7$ µm ?
3. Que mesurerait-on si les deux vibrations étaient en phase ($x_2 = 4\cos(\omega t)$) ?

**Solution**

1. **Forme unique.** On identifie $A = 3$ (devant le cosinus) et $B = 4$ (devant le sinus). L'amplitude :

   $$R = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = 5$$

   Le déphasage :

   $$\cos\varphi = \frac{3}{5} = 0{,}6 \qquad \sin\varphi = \frac{4}{5} = 0{,}8$$

   Le sinus est positif, l'angle est donc entre 0° et 180°, et la calculatrice donne $\varphi \approx 53{,}1°$. D'où :

   $$x(t) \approx 5\cos(\omega t - 53{,}1°)$$

   **Vérification** par la formule de $\cos(a - b)$ :

   $$5\cos(\omega t - \varphi) = 5\cos\varphi\cos(\omega t) + 5\sin\varphi\sin(\omega t)$$

   On remplace $\cos\varphi$ par 0,6 et $\sin\varphi$ par 0,8 :

   $$5\cos(\omega t - \varphi) = 3\cos(\omega t) + 4\sin(\omega t) \;✓$$

2. **Amplitude : 5 µm.**

   - **Déphasage.** Le cosinus et le sinus sont **déphasés** d'un quart de période : quand l'un est à son maximum, l'autre passe par zéro (dessin 2). La somme ne monte donc jamais à 7.
   - **Flèches.** Dans le dessin 3, les deux vibrations sont deux flèches perpendiculaires : elles s'ajoutent comme les côtés d'un triangle rectangle, $\sqrt{3^2 + 4^2} = 5$, pas comme des nombres.

3. **En phase.** Si $x_2 = 4\cos(\omega t)$, les deux maximums tombent en même temps, les flèches sont dans la même direction et

   $$x(t) = 3\cos(\omega t) + 4\cos(\omega t) = 7\cos(\omega t)$$

   L'amplitude vaut **7 µm**. À l'inverse, en opposition de phase ($x_2 = -4\cos(\omega t)$), il ne resterait que 1 µm.

   **Le déphasage décide si deux défauts s'ajoutent ou se compensent en partie.** On mesure donc les phases, pas seulement les amplitudes. C'est aussi pourquoi on équilibre un rotor avec une masse placée **à l'opposé** du balourd.

::: demonstration

**Données.** $x_1(t) = A\cos(\omega t)$ et $x_2(t) = B\sin(\omega t)$, avec $A = 3$ µm et $B = 4$ µm.

**On cherche.** $R > 0$ et $\varphi$ tels que $x_1(t) + x_2(t) = R\cos(\omega t - \varphi)$ pour tout $t$.

**Raisonnement.** Démonstration directe : on développe la forme cherchée, puis on identifie les coefficients de $\cos(\omega t)$ et de $\sin(\omega t)$.

**Étape 1, les formules de l'amplitude et de la phase.**

:::: calcul Identifier les deux écritures
- [3] D'après la formule $\cos(a - b) = \cos a\cos b + \sin a\sin b$ :

  $$R\cos(\omega t - \varphi) = R\cos\varphi\,\cos(\omega t) + R\sin\varphi\,\sin(\omega t)$$

- [3] L'égalité doit être vraie à chaque instant. Quand $\omega t = 0$, le sinus est nul ; quand $\omega t = \pi / 2$, c'est le cosinus. Les coefficients sont donc égaux :

  $$R\cos\varphi = A \qquad R\sin\varphi = B$$

- [4] On élève au carré et on additionne. Comme $\cos^2\varphi + \sin^2\varphi = 1$ :

  $$R^2 = A^2 + B^2$$

- [1] $R$ est une amplitude, donc positive :

  $$R = \sqrt{A^2 + B^2}$$

::::

**Étape 2, l'amplitude en nombres.** On remplace $A$ et $B$ :

$$\sqrt{3^2 + 4^2} = \sqrt{25} = 5 \text{ µm}$$

**Étape 3, la phase en nombres.** Le cosinus de $\varphi$ vaut $3 / 5 = 0{,}6$ et son sinus $4 / 5 = 0{,}8$. Le sinus est positif, donc $\varphi$ est entre 0° et 180° ; la calculatrice donne environ 53,1°.

**Conclusion.** $x(t) \approx 5\cos(\omega t - 53{,}1°)$ : le capteur mesure une amplitude de 5 µm, et non 7 µm.

:::

```python run
from math import cos, sin, atan2, sqrt, degrees, radians

COSINE_PART = 3   # µm, amplitude of the unbalance
SINE_PART = 4     # µm, amplitude of the other motor

amplitude = sqrt(COSINE_PART**2 + SINE_PART**2)
phase = degrees(atan2(SINE_PART, COSINE_PART))


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


print(f"R = {fr(amplitude)} µm ; φ = {fr(phase)}°")
# check at a few instants (ωt in degrees)
for turn in (0, 53.1, 90, 200):
    angle = radians(turn)
    total = COSINE_PART * cos(angle) + SINE_PART * sin(angle)
    single = amplitude * cos(radians(turn - phase))
    print(f"ωt = {fr(turn)}° : somme = {fr(total, 3)}", end=" ; ")
    print(f"5 cos(ωt − φ) = {fr(single, 3)}")
```

![Trois courbes dans le temps : en phase, 7 cos ωt (amplitude 7) ; en quadrature, 3 cos ωt + 4 sin ωt (amplitude 5, maximum en ωt ≈ 53,1°) ; en opposition, −cos ωt (amplitude 1)](img/formules-addition-graphe-ex3.svg)

**Sur le graphe.**

- **Tracé.** Les trois courbes viennent de leurs formules, pour $\omega t$ de 0 à 400°.
- **En phase (orange).** $3\cos\omega t + 4\cos\omega t = 7\cos\omega t$ : maximum 7, en $\omega t = 0$.
- **Décalées d'un quart de période, ou « en quadrature » (bleu).** $3\cos\omega t + 4\sin\omega t \approx 5\cos(\omega t - 53{,}1°)$ : maximum 5, 53,1° plus tard.
- **En opposition (vert).** $3\cos\omega t - 4\cos\omega t = -\cos\omega t$ : amplitude 1, maximum en 180°.
- **Interprétation.** Les deux sources sont les mêmes ; seul le déphasage change le résultat.

## Exercice 7 — Puissance d'un moteur et facteur de puissance (exercice pivot : maintenance électrique)

**Difficulté : 5/5**

Un moteur d'atelier est branché sur le réseau à 50 Hz ($\omega = 100\pi$ rad/s). La tension à ses bornes et le courant qu'il absorbe valent, en volts et en ampères :

$$u(t) = 230\sqrt{2}\cos(\omega t) \qquad i(t) = 10\sqrt{2}\cos(\omega t - \varphi)$$

Les nombres 230 V et 10 A sont les **valeurs efficaces**, celles qu'affiche un multimètre. Le courant est en retard sur la tension, avec $\cos\varphi = 0{,}8$. La puissance reçue à chaque instant est $p(t) = u(t) \times i(t)$, en watts.

Le nombre $\cos\varphi$ s'appelle le **facteur de puissance**. Pour cet exercice, le règlement de l'usine demande au moins 0,93. En dessous, on ajoute des condensateurs, qui réduisent le retard du courant : c'est une **compensation**.

![Exercice 7 : sur une période de 20 ms, la tension u(t) = 230√2 cos(ωt), d'amplitude ≈ 325 V (bleu, échelle de gauche), et le courant i(t) = 10√2 cos(ωt − φ), d'amplitude ≈ 14,1 A (orange, échelle de droite), en retard de φ ≈ 36,9° (≈ 2,05 ms), avec cos φ = 0,8](img/formules-addition-puissance.svg)

**Rappel.** La [valeur moyenne d'une fonction](../fil-1-linearite/integrales.md#la-valeur-moyenne) $f$ sur $[a ; b]$ est l'intégrale de $f$ sur cet intervalle, divisée par $b - a$. C'est la hauteur du rectangle qui a la même aire que la courbe.

1. Avec les formules d'addition, montrer que $2\cos A \cos B = \cos(A + B) + \cos(A - B)$, puis que $p(t) = 2\,300\left[\cos\varphi + \cos(2\omega t - \varphi)\right]$.
2. Calculer la valeur moyenne de $p$ sur une période $T = 0{,}02$ s. On la note $P$ : c'est elle qui compte pour l'énergie consommée.
3. Entre quelles valeurs $p(t)$ varie-t-elle ? Pendant quelle part du temps est-elle négative ?
4. Le moteur respecte-t-il le règlement de l'usine ?

**Solution**

1. **Produit de cosinus.** On additionne $\cos(A + B) = \cos A\cos B - \sin A\sin B$ et $\cos(A - B) = \cos A\cos B + \sin A\sin B$ : les sinus s'éliminent, et il reste $2\cos A\cos B$. Avec $A = \omega t$ et $B = \omega t - \varphi$, on a $A + B = 2\omega t - \varphi$ et $A - B = \varphi$. Le facteur devant le produit vaut $230\sqrt{2} \times 10\sqrt{2} = 4\,600$, d'où la formule.
2. **Puissance moyenne.** La moyenne de $\cos(2\omega t - \varphi)$ sur $T$ est nulle (deux oscillations complètes). Il reste $P = 2\,300 \times 0{,}8 = 1\,840$ W.
3. **Valeurs extrêmes.** Le cosinus varie entre −1 et 1 : $p$ varie de $2\,300 \times (0{,}8 - 1) = -460$ W à $2\,300 \times 1{,}8 = 4\,140$ W. Elle est négative quand $\cos(2\omega t - \varphi) < -0{,}8$, soit environ 20,5 % du temps.
4. **Règlement.** $\cos\varphi = 0{,}8 < 0{,}93$ : le moteur ne respecte pas le règlement.

::: demonstration

**Données.** $u(t) = U\sqrt{2}\cos(\omega t)$ et $i(t) = I\sqrt{2}\cos(\omega t - \varphi)$, avec $U = 230$ V et $I = 10$ A ; $\omega = 100\pi$ rad/s ; $T = 0{,}02$ s ; $\cos\varphi = 0{,}8$ ; seuil du règlement 0,93.

**On cherche.** L'expression de $p(t)$, sa valeur moyenne $P$, ses valeurs extrêmes, la part du temps où elle est négative, puis la conformité.

**Raisonnement.** Démonstration directe : formules d'addition, valeur moyenne par une primitive, puis étude du signe d'un cosinus sur le cercle trigonométrique.

**Étape 1, l'expression de $p$.**

:::: calcul Du produit de deux cosinus à une somme
- [3] On additionne membre à membre les formules de $\cos(a + b)$ et de $\cos(a - b)$ :

  $$\cos(a + b) + \cos(a - b) = 2\cos a\cos b$$

- [3] La puissance est le produit $u(t) \times i(t)$, et $\sqrt{2} \times \sqrt{2} = 2$ :

  $$p(t) = 2\,U I\cos(\omega t)\cos(\omega t - \varphi)$$

- [4] On prend $a = \omega t$ et $b = \omega t - \varphi$ : la somme vaut $2\omega t - \varphi$ et la différence $\varphi$.
- [1] La puissance instantanée :

  $$p(t) = U I\left[\cos(2\omega t - \varphi) + \cos\varphi\right]$$

::::

**Étape 2, la valeur moyenne.**

:::: calcul La moyenne sur une période
- [3] Une primitive de $\cos(2\omega t - \varphi)$ est $\sin(2\omega t - \varphi) / (2\omega)$ :

  $$\int_0^T \cos(2\omega t - \varphi)\,\mathrm{d}t = \frac{\sin(2\omega T - \varphi) - \sin(-\varphi)}{2\omega}$$

- [4] La période vérifie $\omega T = 2\pi$, donc $2\omega T = 4\pi$. Le sinus reprend la même valeur : l'intégrale est nulle.
- [1] Il reste la moyenne de la constante $U I\cos\varphi$ :

  $$P = U I\cos\varphi$$

::::

**Étape 3, les extrêmes et le signe.** Un cosinus varie entre $-1$ et 1, et les deux bornes sont atteintes pendant une période. Donc :

$$p_{\min} = U I(\cos\varphi - 1) \qquad p_{\max} = U I(\cos\varphi + 1)$$

La puissance est négative quand $\cos\theta < -\cos\varphi$, avec $\theta = 2\omega t - \varphi$. Sur un tour, c'est vrai entre $\pi - \varphi$ et $\pi + \varphi$, un arc de $2\varphi$. Comme $\theta$ tourne à vitesse constante, la part du temps $\tau$ est :

$$\tau = \frac{2\varphi}{2\pi} = \frac{\varphi}{\pi}$$

**Étape 4, les puissances en nombres.** Le produit $230 \times 10$ vaut 2 300. La puissance moyenne :

$$2\,300 \times 0{,}8 = 1\,840 \text{ W}$$

La plus petite et la plus grande valeur sont $2\,300 \times (0{,}8 - 1) = -460$ W et $2\,300 \times (0{,}8 + 1) = 4\,140$ W.

**Étape 5, la part du temps en nombres.** La touche Arccos, en radians, donne 0,6435 pour un cosinus de 0,8 :

$$\frac{0{,}6435}{\pi} \approx 0{,}205$$

**Étape 6, le règlement.** Le facteur de puissance, 0,8, est inférieur à 0,93.

**Conclusion.** $p(t) = 2\,300[0{,}8 + \cos(2\omega t - \varphi)]$ ; la puissance moyenne vaut 1 840 W. La puissance varie de −460 W à 4 140 W et elle est négative environ 20,5 % du temps. Avec un facteur de puissance de 0,8, le moteur ne respecte pas le règlement.

:::

```python run
from math import pi, cos, acos, sqrt

VOLTAGE = 230          # V, effective voltage
CURRENT = 10           # A, effective current
POWER_FACTOR = 0.8     # cos φ
RULE = 0.93            # minimal power factor in the plant
FREQUENCY = 50         # Hz
SAMPLES = 100_000


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")

omega = 2 * pi * FREQUENCY
period = 1 / FREQUENCY
phi = acos(POWER_FACTOR)
apparent = VOLTAGE * CURRENT


def power(t):
    u = VOLTAGE * sqrt(2) * cos(omega * t)
    i = CURRENT * sqrt(2) * cos(omega * t - phi)
    return u * i

values = [power(period * k / SAMPLES) for k in range(SAMPLES)]
print(f"moyenne de p sur une période ≈ {fr(sum(values) / SAMPLES)} W")
print(f"2 300 × 0,8 = {fr(apparent * POWER_FACTOR)} W")
print(f"p varie de {fr(min(values))} W à {fr(max(values))} W")
negative = sum(1 for v in values if v < 0) / SAMPLES
print(f"p < 0 pendant {fr(100 * negative, 1)} % du temps")
print(f"théorie : {fr(100 * phi / pi, 1)} %")
print("règlement respecté :", "oui" if POWER_FACTOR >= RULE else "non")
```

![Exercice 7 : puissance instantanée p(t) = 2 300 (0,8 + cos(2ωt − φ)) en W, sur une période de 20 ms ; elle oscille deux fois par période entre −460 W et 4 140 W ; sa valeur moyenne vaut 2 300 × 0,8 = 1 840 W ; elle est négative environ 20,5 % du temps (zones rouges)](img/formules-addition-puissance-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La puissance oscille deux fois plus vite que la tension : deux bosses par période de 20 ms.
- **Ligne verte.** La moyenne, 1 840 W : les aires au-dessus et en dessous de cette ligne se compensent.
- **Zones rouges.** La puissance est négative : le moteur renvoie de l'énergie au réseau, environ 20,5 % du temps.
- **Interprétation.** À tension et courant égaux, plus $\varphi$ est grand, plus la ligne verte descend et plus les zones rouges grossissent. Le réseau transporte autant de courant pour moins de puissance utile.

**Décision : le facteur de puissance, 0,8, est inférieur aux 0,93 demandés. On ajoute des condensateurs. On garde le moteur, qui reçoit toujours 1 840 W en moyenne.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un élève pense que le cosinus de 90° est la somme du cosinus de 60° et de celui de 30°. Comment voir vite qu'il a tort ?
2. Quelle est la valeur exacte de $\sin 15°$ ? Partez de 45° et de 30°.
3. Un angle $a$ a pour sinus un tiers. Combien vaut $\cos 2a$ ?
4. Quelle est l'amplitude de la vibration $5\cos(\omega t) + 12\sin(\omega t)$, en µm ?
5. Cette question vient du cours sur les radians. Quelles sont les coordonnées du point du cercle trigonométrique placé à l'angle $2\pi / 3$ ?

**Solution**

1. **La somme dépasse 1.** Elle vaut environ 1,37, alors que le cosinus de 90° est nul. À revoir : [Les angles s'additionnent, les cosinus non](#les-angles-s-additionnent-les-cosinus-non).
2. **(√6 − √2) / 4**, soit environ 0,259. On prend le sinus de la différence entre 45° et 30°. À revoir : [Soustraction](#soustraction).
3. **7/9.** On retire de 1 le double du carré du sinus, soit 2/9. À revoir : [Duplication](#duplication).
4. **13 µm.** 25 plus 144 font 169, qui est le carré de 13. À revoir : [Somme de deux sinusoïdes de même pulsation](#somme-de-deux-sinusoides-de-meme-pulsation).
5. **(−1/2 ; √3/2).** L'angle vaut 120° : le point est à gauche de l'axe vertical et au-dessus de l'axe horizontal. À revoir : [Radians et cercle trigonométrique](radians-cercle-trigo.md).

## L'essentiel

- Deux rotations enchaînées :
  - $\boldsymbol{\cos(a + b) = \cos a \cos b - \sin a \sin b}$
  - $\boldsymbol{\sin(a + b) = \sin a \cos b + \cos a \sin b}$
- Duplication :
  - $\boldsymbol{\sin 2a = 2\sin a\cos a}$
  - $\boldsymbol{\cos 2a = \cos^2 a - \sin^2 a}$
- Remplacer un carré par un cosinus simple :
  - $\boldsymbol{\cos^2 a = \dfrac{1 + \cos 2a}{2}}$
- Deux sinusoïdes de même fréquence font une seule sinusoïde :
  - $\boldsymbol{A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)}$
  - $\boldsymbol{R = \sqrt{A^2 + B^2}}$
- À quoi cela sert : faire tourner une pièce dans un programme, prévoir l'amplitude de deux vibrations, calculer une puissance moyenne.
- Image mentale : un point qui tourne de $a$, puis de $b$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Valeur exacte d'un angle composé | décomposer (15° = 45° − 30°), formule d'addition | Exemple travaillé, Exercice 2 |
| Cosinus et sinus d'une somme connue par ses termes | $\cos(a + b)$, $\sin(a + b)$ | Exercice 1 |
| Passer de $a$ à $2a$ | duplication | Exercice 3 |
| Remplacer un carré de cosinus | $\cos^2 a = (1 + \cos 2a) / 2$ | Les formules |
| Remplacer $1 - \cos\theta$ par un carré | $1 - \cos\theta = 2\sin^2(\theta / 2)$ | Exercice 4 |
| Faire tourner un point | $X' = X\cos\beta - Y\sin\beta$, $Y' = X\sin\beta + Y\cos\beta$ | Exercice 5 |
| Additionner deux vibrations | $R = \sqrt{A^2 + B^2}$, $\cos\varphi = A / R$ et $\sin\varphi = B / R$ | Exercice 6 |
| Calculer une puissance moyenne | $2\cos A\cos B = \cos(A + B) + \cos(A - B)$, puis moyenne | Exercice 7 |
| Contrôler une formule | tester $a = b = 0$ ou $a = b = 45°$ | Pièges classiques |

# Ressources et liens

## Sources du cours

- [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) : preuves « Les formules d'addition par le produit scalaire », « Les formules de soustraction ».
- [Jérôme Germoni, *Fonctions trigonométriques*, université Lyon 1, 2011](https://licence-math.univ-lyon1.fr/lib/exe/fetch.php?media=pmi%3Aalgebre_trigonometrie.pdf) : preuves « De l'addition à la duplication, puis à la linéarisation », « Une seule sinusoïde pour en remplacer deux ».
- [Programme de physique-chimie et mathématiques de terminale STI2D, Éduscol, 2019](https://eduscol.education.gouv.fr/sites/default/files/document/spe261annexe1158935pdf-84513.pdf) : énoncés de la duplication, de la linéarisation et de la transformation de deux sinusoïdes en une seule.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer les formules d'addition](https://youtu.be/WcTWAazcXds)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer les formules de duplication](https://youtu.be/RPtAUl3oLco)
- [YouTube — formules d'addition et de duplication](https://www.youtube.com/results?search_query=yvan+monka+formules+addition+duplication+trigonom%C3%A9trie)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
