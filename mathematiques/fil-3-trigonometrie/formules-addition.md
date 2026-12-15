---
id: Timmy-MAT-TRI-FADD-001
titre: Formules d'addition : enchaîner deux rotations, additionner deux vibrations
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, formules d'addition, duplication, trigonométrie, vibrations, déphasage]
ordre: 3
resume: cos(a + b) et sin(a + b) vus comme deux rotations enchaînées, les formules de duplication, puis la somme de deux vibrations déphasées en une seule sinusoïde.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) · **Sert à** : [nombres complexes](nombres-complexes.md) (Tle), où ces formules deviennent $e^{ia} \cdot e^{ib} = e^{i(a+b)}$ → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes et trigonométrie : formules d'addition et de duplication à partir du produit scalaire (aussi en terminale STI2D ; fiche F111 du BUT)

# Ce que la notion représente

## Un point qui tourne deux fois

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
Sur le cercle trigonométrique (rayon 1), un point qui a tourné d'un angle $a$ depuis $(1 \,; 0)$ se trouve en $(\cos a \,; \sin a)$ : le cosinus est sa projection sur l'axe horizontal, le sinus sa projection sur l'axe vertical.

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

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal : le point remonte le long du cercle, son abscisse **diminue** pendant que son ordonnée augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
:::

::: niveau Première
Le réflexe naturel serait d'écrire $\cos(a + b) = \cos a + \cos b$. C'est faux : le cosinus d'un réel est l'abscisse d'un point du cercle trigonométrique, il reste entre $-1$ et 1. Or $\cos 0 = 1$, donc $\cos 0 + \cos 0 = 2$, alors que $\cos(0 + 0) = 1$.

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal : le point remonte le long du cercle, son abscisse **diminue** pendant que son ordonnée augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
:::

::: niveau Terminale
Le réflexe naturel serait d'écrire $\cos(a + b) = \cos a + \cos b$. C'est faux : un cosinus ne dépasse jamais 1, alors que $\cos 0 + \cos 0 = 2$.

Tourner deux fois ne fait pas « avancer deux fois » sur l'axe horizontal : le point remonte le long du cercle, sa projection horizontale **diminue** pendant que sa projection verticale augmente. Le cosinus du résultat dépend donc **aussi** des sinus.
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
La deuxième utilité des formules est moins visible et plus importante en mécanique. Une vibration régulière ressemble à l'ombre d'un point qui tourne à vitesse constante sur un cercle de rayon $A$ : sur l'axe horizontal, l'ombre fait des allers-retours entre $-A$ et $A$. Le nombre $A$ est l'**amplitude** de la vibration.

Quand **deux** sources vibrent au même rythme sur la même machine, le capteur mesure leur somme : **encore une seule** vibration régulière, décalée dans le temps (le **déphasage**). Son amplitude n'est pas la somme des deux : 3 µm et 4 µm décalés d'un quart de tour donnent 5 µm, l'hypoténuse du triangle rectangle de côtés 3 et 4.
:::

::: niveau Première
La deuxième utilité des formules est moins visible et plus importante en mécanique. Dans une vibration régulière, le déplacement à l'instant $t$ vaut $A\cos(\omega t)$ : c'est l'abscisse d'un point qui tourne sur un cercle de rayon $A$, à la vitesse angulaire $\omega$ (la **pulsation**, en rad/s). Le nombre $A$ est l'**amplitude**.

Quand **deux** sources vibrent à la même pulsation sur la même machine, le capteur mesure leur somme, par exemple $3\cos(\omega t) + 4\sin(\omega t)$ en µm. Les formules d'addition montrent que c'est **encore une seule** vibration, avec une nouvelle amplitude et un décalage dans le temps, le **déphasage**. Ici l'amplitude vaut 5 µm, pas 7.
:::

::: niveau Terminale
La deuxième utilité des formules est moins visible et plus importante en mécanique. Une vibration régulière s'écrit $A\cos(\omega t)$ ou $B\sin(\omega t)$ : une sinusoïde d'amplitude $A$ ou $B$ et de pulsation $\omega$.

Quand **deux** sources vibrent à la même fréquence sur la même machine, le capteur mesure leur somme. Les formules d'addition montrent que cette somme est **encore une seule sinusoïde**, avec une nouvelle amplitude et un décalage dans le temps, le **déphasage**. Et la nouvelle amplitude n'est pas la somme des deux.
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

Ce point est aussi $(\cos(a + b) \,; \sin(a + b))$. On lit les deux coordonnées :

$$\cos(a + b) = \cos a \cos b - \sin a \sin b$$

$$\sin(a + b) = \sin a \cos b + \cos a \sin b$$

Le signe **moins** dans le cosinus vient du vecteur $(-\sin b \,; \cos b)$ : en tournant, le vecteur $\vec{\jmath}$ part vers la gauche.

![1. Sur le cercle de rayon 1, a = 30° puis b = 45° : le point de a + b = 75° a pour abscisse cos 75° ≈ 0,6124 − 0,3536 ≈ 0,259. 2. cos² a oscille entre 0 et 1 autour de ½ et coïncide avec (1 + cos 2a)/2. 3. 3 cos ωt + 4 sin ωt : flèches 3 et 4 bout à bout, résultante R = 5 à φ ≈ 53,1°](img/formules-addition-formules.svg)

**Ce que cela représente.**

- **Données.** Panneau 1 du dessin : sur le cercle de rayon 1, la flèche bleue fait l'angle $a = 30°$, puis on tourne encore de $b = 45°$ (arc violet) ; la flèche orange arrive à $75°$.
- **Méthode.** $75° = 30° + 45°$ : le cosinus de $75°$, abscisse du pied de la flèche orange, se calcule par la formule d'addition, sans rapporteur.
- **Résultat.** On obtient :

  $$\cos 75° = \cos 30° \cos 45° - \sin 30° \sin 45° \approx 0{,}6124 - 0{,}3536 \approx 0{,}259$$

- **Interprétation.** $0{,}259 < \cos 30° \approx 0{,}866$ : le point a reculé vers l'axe vertical. C'est le « moins » de la formule qui le fait reculer.

## Soustraction

Tourner de $-b$, c'est tourner de $b$ dans l'autre sens. Comme $\cos(-b) = \cos b$ et $\sin(-b) = -\sin b$, il suffit de changer le signe des termes qui contiennent $\sin b$ :

$$\cos(a - b) = \cos a \cos b + \sin a \sin b$$

$$\sin(a - b) = \sin a \cos b - \cos a \sin b$$

## Duplication

Avec $b = a$, on tourne deux fois du même angle. Les formules d'addition donnent :

$$\sin 2a = 2 \sin a \cos a$$

$$\cos 2a = \cos^2 a - \sin^2 a$$

Comme $\cos^2 a + \sin^2 a = 1$ (relation vue en Première sur le cercle trigonométrique), on peut remplacer l'un des deux carrés par l'autre, ce qui donne deux autres écritures utiles :

$$\cos 2a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$$

En les retournant, on obtient la **linéarisation**, qui remplace un carré par un cosinus simple :

$$\cos^2 a = \frac{1 + \cos 2a}{2}$$

**Ce que cela représente.**

- **Données.** Panneau 2 du dessin : la courbe bleue $\cos^2 a$, la courbe orange en pointillés $\dfrac{1 + \cos 2a}{2}$ et la ligne verte $y = \dfrac{1}{2}$.
- **Méthode.** Un carré est positif : $0 \leq \cos^2 a \leq 1$ ; la courbe oscille deux fois par tour autour de $\dfrac{1}{2}$.
- **Résultat.** La courbe orange se pose exactement sur la bleue : $\cos^2 a = \dfrac{1 + \cos 2a}{2}$, la même fonction écrite sans carré.
- **Interprétation.** La valeur moyenne, $\dfrac{1}{2}$, se lit directement : c'est elle qui donne la puissance moyenne d'un signal.

## Somme de deux sinusoïdes de même pulsation

On veut écrire $A\cos(\omega t) + B\sin(\omega t)$ comme une seule sinusoïde $R\cos(\omega t - \varphi)$. On développe la forme cherchée avec la formule de $\cos(a - b)$ :

$$R\cos(\omega t - \varphi) = R\cos\varphi\,\cos(\omega t) + R\sin\varphi\,\sin(\omega t)$$

Pour que ce soit égal à $A\cos(\omega t) + B\sin(\omega t)$ à chaque instant, il faut les mêmes coefficients devant $\cos(\omega t)$ et devant $\sin(\omega t)$ :

$$R\cos\varphi = A \qquad R\sin\varphi = B$$

Ce sont les coordonnées d'un point à la distance $R$ de l'origine, dans la direction $\varphi$. D'après le théorème de Pythagore :

$$R = \sqrt{A^2 + B^2}$$

$$\cos\varphi = \frac{A}{R} \qquad \sin\varphi = \frac{B}{R}$$

Image à garder : chaque vibration est une **flèche** (longueur = amplitude, direction = phase), et la somme des vibrations est la somme des flèches. On appelle cela la représentation de **Fresnel**.

**Ce que cela représente.**

- **Données.** Panneau 3 du dessin : la vibration $3\cos(\omega t) + 4\sin(\omega t)$ ; la flèche bleue $A = 3$ est horizontale, la flèche violette $B = 4$ part de son bout, vers le haut.
- **Méthode.** La flèche orange, de l'origine au bout de la violette, est la vibration totale : l'hypoténuse d'un triangle rectangle, donc $R^2 = A^2 + B^2$.
- **Résultat.** On obtient :

  $$R = \sqrt{3^2 + 4^2} = \sqrt{25} = 5 \qquad \cos\varphi = \frac{3}{5} = 0{,}6 \qquad \sin\varphi = \frac{4}{5} = 0{,}8 \qquad \varphi \approx 53{,}1°$$

- **Interprétation.** Deux vibrations d'amplitude 3 et 4 ne font pas 7, mais 5 : elles ne culminent pas au même instant.

| Formule | Ce qu'elle fait | Exemple GMP |
|---|---|---|
| addition | valeurs exactes d'angles composés (15°, 75°…) | angles de cotation, pentes |
| duplication | passer de l'angle $a$ à $2a$ | bielle-manivelle, efforts sur une came |
| linéarisation | supprimer un carré | puissance moyenne d'un signal |
| somme de sinusoïdes | deux vibrations → une seule | amplitude réelle d'une machine |

En Terminale, ces formules sont au programme de l'option **mathématiques expertes** et de la voie **STI2D** ; elles ne font pas partie de la spécialité seule. Elles reviennent au BUT avec les fonctions trigonométriques (fiche F111) et les vibrations.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Cercle trigo<br/>(1ère)"] --> N["Formules<br/>d'addition (Tle)"]
    N --> E1["Complexes (Tle)<br/>eⁱᵃ · eⁱᵇ = eⁱ⁽ᵃ⁺ᵇ⁾"]
    N --> E2["Vibrations (BUT)<br/>sinusoïdes"]
    E1 --> E3["Rotations (fil 2)<br/>matrices R(a)"]
```

Le cercle trigonométrique donnait la position d'**un** point tournant. Les formules d'addition enchaînent **deux** rotations. La démonstration ci-dessus n'est rien d'autre que le produit de deux matrices de rotation, $R(a)\,R(b) = R(a + b)$ ([matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md), fil 2), lu case par case.

Le maillon suivant, les [nombres complexes](nombres-complexes.md), fait encore mieux : il code un point tournant par un seul nombre $e^{ia}$, et enchaîner deux rotations devient une simple multiplication, $e^{ia} \cdot e^{ib} = e^{i(a + b)}$. Les formules d'addition y sont cachées, et on n'a plus besoin de les retenir.

# Exemple travaillé

**Valeur exacte de $\cos 15°$**, sans calculatrice.

**Étape 1, décomposer.** On cherche deux angles dont on connaît les valeurs exactes et dont la somme ou la différence vaut 15° : $15° = 45° - 30°$.

**Étape 2, choisir la formule.** C'est une différence, on prend $\cos(a - b) = \cos a \cos b + \sin a \sin b$ avec $a = 45°$ et $b = 30°$.

**Étape 3, remplacer.** Avec $\cos 45° = \sin 45° = \frac{\sqrt{2}}{2}$, $\cos 30° = \frac{\sqrt{3}}{2}$ et $\sin 30° = \frac{1}{2}$ :

$$\cos 15° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

$$\cos 15° = \frac{\sqrt{6}}{4} + \frac{\sqrt{2}}{4} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

**Étape 4, vérifier** à la calculatrice (en degrés) :

$$\frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}9659$$

et $\cos 15° \approx 0{,}9659$ ✓. Contrôle de bon sens : 15° est un petit angle, son cosinus doit être proche de 1.

![1. Sur le cercle trigonométrique, les rayons à 45°, 30° et 15° ; l'angle de 15° est l'écart entre 45° et 30°, et son point a pour abscisse ≈ 0,966. 2. La courbe de cos de 0 à 90°, avec cos 15° ≈ 0,966, cos 30° ≈ 0,866 et cos 45° ≈ 0,707 ; la barre grise montre cos 45° − cos 30° ≈ −0,159](img/formules-addition-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Le rayon vert à $15° = 45° - 30°$ est l'écart entre le rayon bleu (45°) et le rayon orange (30°) ; son point est presque sur l'axe horizontal, $\cos 15° \approx 0{,}966$.
- **Panneau 2.** La courbe exacte de $\cos$ entre 0 et 90° donne les trois valeurs :

  $$\cos 15° \approx 0{,}966 \qquad \cos 30° = \frac{\sqrt{3}}{2} \approx 0{,}866 \qquad \cos 45° = \frac{\sqrt{2}}{2} \approx 0{,}707$$

- **Barre grise.** La « formule » fausse donnerait :

  $$\cos 45° - \cos 30° \approx 0{,}707 - 0{,}866 \approx -0{,}159$$

- **Interprétation.** Ce nombre est **négatif**, alors que la courbe est au-dessus de l'axe sur tout l'intervalle : on ne soustrait pas les cosinus, il faut la formule complète.

# Pièges classiques

> **Piège classique** : écrire $\cos(a + b) = \cos a + \cos b$. Test immédiat avec $a = b = 0$ : $\cos 0 = 1$, mais $\cos 0 + \cos 0 = 2$. Une formule qui échoue sur un cas simple est fausse.

> **Piège n°2** : se tromper de signe. Dans $\cos(a + b)$ le signe du milieu est **moins** ; dans $\sin(a + b)$ il est **plus**. Moyen de contrôle : avec $a = b = 45°$, $\cos 90° = 0 = \frac{1}{2} - \frac{1}{2}$ ✓.

> **Piège n°3** : croire que $\sin 2a = 2 \sin a$. Le sinus double seulement pour de tout petits angles : $\sin 60° \approx 0{,}87$, alors que $2 \sin 30° = 1$. La vraie formule est $\sin 2a = 2 \sin a \cos a$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Valeurs exactes

Calculer les valeurs exactes de $\sin 75°$ et $\cos 75°$.

**Solution**

On décompose : $75° = 45° + 30°$, une somme, donc on prend les formules d'addition.

1. **Sinus.** On applique $\sin(a + b) = \sin a \cos b + \cos a \sin b$ :

   $$\sin 75° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

   $$\sin 75° = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}966$$

2. **Cosinus.** On applique $\cos(a + b) = \cos a \cos b - \sin a \sin b$ :

   $$\cos 75° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} - \frac{\sqrt{2}}{2} \cdot \frac{1}{2}$$

   On multiplie les fractions, puis on met au même dénominateur :

   $$\cos 75° = \frac{\sqrt{6} - \sqrt{2}}{4} \approx 0{,}259$$

::: demonstration

**Données.** $\cos 45° = \sin 45° = \frac{\sqrt{2}}{2}$ ; $\cos 30° = \frac{\sqrt{3}}{2}$ ; $\sin 30° = \frac{1}{2}$.

**On cherche.** Les valeurs exactes de $\sin 75°$ et $\cos 75°$.

**Raisonnement.** Démonstration directe : on décompose 75° en 45° + 30°, puis on applique les formules d'addition.

**Étape 1, décomposer l'angle.** $75° = 45° + 30°$, somme de deux angles dont on connaît les valeurs exactes.

**Étape 2, le sinus.** D'après la formule d'addition $\sin(a + b) = \sin a \cos b + \cos a \sin b$ ([sa démonstration](https://www.demonstrations-mathematiques.com/formules-des-operations-trigonometriques/)) :

$$\sin 75° = \sin 45° \cos 30° + \cos 45° \sin 30°$$

On remplace par les valeurs remarquables $\sin 45° = \cos 45° = \dfrac{\sqrt{2}}{2}$, $\cos 30° = \dfrac{\sqrt{3}}{2}$ et $\sin 30° = \dfrac{1}{2}$ :

$$\sin 75° = \frac{\sqrt{2}}{2} \times \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \times \frac{1}{2}$$

On multiplie les fractions : $\sqrt{2} \times \sqrt{3} = \sqrt{6}$ et $2 \times 2 = 4$ ; puis on met au même dénominateur.

$$\sin 75° = \frac{\sqrt{6}}{4} + \frac{\sqrt{2}}{4} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

**Étape 3, le cosinus.** D'après la formule $\cos(a + b) = \cos a \cos b - \sin a \sin b$ :

$$\cos 75° = \cos 45° \cos 30° - \sin 45° \sin 30°$$

On remplace par les mêmes valeurs remarquables, puis on multiplie les fractions :

$$\cos 75° = \frac{\sqrt{6}}{4} - \frac{\sqrt{2}}{4} = \frac{\sqrt{6} - \sqrt{2}}{4}$$

**Conclusion.** Les valeurs exactes sont :

$$\sin 75° = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}966$$

et

$$\cos 75° = \frac{\sqrt{6} - \sqrt{2}}{4} \approx 0{,}259$$

:::

```python run
from math import sin, cos, sqrt, radians

print(f"sin 75° = {sin(radians(75)):.4f} ; (√6 + √2)/4 = {(sqrt(6) + sqrt(2)) / 4:.4f}")
print(f"cos 75° = {cos(radians(75)):.4f} ; (√6 − √2)/4 = {(sqrt(6) - sqrt(2)) / 4:.4f}")
```

On retrouve $\sin 75° = \cos 15°$ : deux angles **complémentaires** (leur somme fait 90°) échangent sinus et cosinus, car tourner de 90° échange les deux axes.

![Sur le cercle trigonométrique, le point à 75° a pour coordonnées ≈ (0,259 ; 0,966) et le point à 15° a pour coordonnées ≈ (0,966 ; 0,259) : ils sont symétriques par rapport à la diagonale y = x](img/formules-addition-graphe-ex1.svg)

**Sur le graphe.**

- **Point orange.** À 75° : $(\cos 75° \,;\, \sin 75°) \approx (0{,}259 \,;\, 0{,}966)$.
- **Point bleu.** À 15° : $(\cos 15° \,;\, \sin 15°) \approx (0{,}966 \,;\, 0{,}259)$, les mêmes nombres échangés.
- **Diagonale.** La droite $y = x$ fait 45° : $75 - 45 = 30°$ au-dessus, $45 - 15 = 30°$ en dessous.
- **Interprétation.** Les deux points sont symétriques par rapport à la diagonale, qui échange abscisse et ordonnée, donc cosinus et sinus.

## Exercice 2 — Duplication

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

**Étape 1, le sinus.** Pour tout réel $a$, $\cos^2 a + \sin^2 a = 1$, donc :

$$\sin^2 a = 1 - \cos^2 a$$

On remplace $\cos^2 a$ par $0{,}8^2 = 0{,}64$ :

$$\sin^2 a = 1 - 0{,}64 = 0{,}36$$

L'angle $a$ est aigu, donc $\sin a > 0$ et :

$$\sin a = \sqrt{0{,}36} = 0{,}6$$

**Étape 2, le sinus double.** D'après la formule de duplication ([sa démonstration](https://www.demonstrations-mathematiques.com/formules-des-operations-trigonometriques/)) :

$$\sin 2a = 2 \sin a \cos a$$

On remplace $\sin a$ et $\cos a$ par leurs valeurs :

$$\sin 2a = 2 \times 0{,}6 \times 0{,}8 = 0{,}96$$

**Étape 3, le cosinus double.** D'après la formule de duplication :

$$\cos 2a = \cos^2 a - \sin^2 a$$

On remplace $\cos^2 a$ et $\sin^2 a$ par leurs valeurs :

$$\cos 2a = 0{,}64 - 0{,}36 = 0{,}28$$

**Conclusion.** $\sin a = 0{,}6$, $\sin 2a = 0{,}96$ et $\cos 2a = 0{,}28$.

:::

```python run
from math import acos, sin, cos

a = acos(0.8)  # l'angle aigu dont le cosinus vaut 0,8 (en radians)
print(f"sin a = {sin(a):.2f} ; sin 2a = {sin(2 * a):.2f} ; cos 2a = {cos(2 * a):.2f}")
```

![Sur le cercle trigonométrique, l'angle a d'environ 36,9° a pour point (0,8 ; 0,6) ; l'angle 2a d'environ 73,7° a pour point (0,28 ; 0,96)](img/formules-addition-graphe-ex2.svg)

**Sur le graphe.**

- **Angle $a$.** La calculatrice donne, à partir de $\cos a = 0{,}8$ : $a \approx 36{,}9°$, donc $2a \approx 73{,}7°$.
- **Point bleu.** À l'angle $a$ : $(0{,}8 \,;\, 0{,}6)$.
- **Point orange.** À l'angle $2a$ : $(0{,}28 \,;\, 0{,}96)$, les valeurs calculées.
- **Interprétation.** En doublant l'angle, le point monte le long du cercle, mais son ordonnée reste $\leq 1$ : elle passe de 0,6 à 0,96, pas à $2 \times 0{,}6 = 1{,}2$. Le sinus ne double pas.

## Exercice 3 — Deux vibrations sur une machine (exercice pivot : maintenance)

**Énoncé.** Sur le bâti d'une machine, deux sources vibrent à la même fréquence : un balourd (une masse mal répartie sur un rotor) donne $x_1(t) = 3\cos(\omega t)$ et un moteur voisin $x_2(t) = 4\sin(\omega t)$, en µm. Un capteur posé sur le bâti mesure la vibration totale.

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

   $$5\cos(\omega t - \varphi) = 3\cos(\omega t) + 4\sin(\omega t) \;✓$$

2. **Amplitude : 5 µm.**

   - **Déphasage.** Le cosinus et le sinus sont **déphasés** d'un quart de période : quand l'un est à son maximum, l'autre passe par zéro (dessin 2). La somme ne monte donc jamais à 7.
   - **Flèches.** Dans le dessin 3, les deux vibrations sont deux flèches perpendiculaires : elles s'ajoutent comme les côtés d'un triangle rectangle, $\sqrt{3^2 + 4^2} = 5$, pas comme des nombres.

3. **En phase.** Si $x_2 = 4\cos(\omega t)$, les deux maximums tombent en même temps, les flèches sont dans la même direction et

   $$x(t) = 3\cos(\omega t) + 4\cos(\omega t) = 7\cos(\omega t)$$

   L'amplitude vaut **7 µm**. À l'inverse, en opposition de phase ($x_2 = -4\cos(\omega t)$), il ne resterait que 1 µm.

   **Le déphasage décide si deux défauts s'ajoutent ou se compensent en partie.** C'est pourquoi l'analyse vibratoire mesure les phases, pas seulement les amplitudes, et pourquoi on équilibre un rotor en ajoutant une masse placée **à l'opposé** du balourd.

::: demonstration

**Données.** $x_1(t) = 3\cos(\omega t)$ et $x_2(t) = 4\sin(\omega t)$, en µm.

**On cherche.** $R > 0$ et $\varphi$ tels que $x_1(t) + x_2(t) = R\cos(\omega t - \varphi)$ pour tout $t$.

**Raisonnement.** Démonstration directe : on développe la forme cherchée, puis on identifie les coefficients de $\cos(\omega t)$ et de $\sin(\omega t)$.

**Étape 1, développer la forme cherchée.** D'après la formule $\cos(a - b) = \cos a \cos b + \sin a \sin b$ :

$$R\cos(\omega t - \varphi) = R\cos\varphi\,\cos(\omega t) + R\sin\varphi\,\sin(\omega t)$$

**Étape 2, identifier les coefficients.** L'égalité doit être vraie pour tout $t$, donc :

$$R\cos\varphi = 3 \qquad R\sin\varphi = 4$$

**Étape 3, l'amplitude.** On élève au carré et on additionne, puis on utilise $\cos^2\varphi + \sin^2\varphi = 1$ :

$$R^2 = 3^2 + 4^2 = 25$$

$R$ est une amplitude, donc positive : on prend la racine carrée, $\sqrt{25} = 5$.

$$R = 5$$

**Étape 4, la phase.**

$$\cos\varphi = \frac{3}{5} = 0{,}6 \qquad \sin\varphi = \frac{4}{5} = 0{,}8$$

Le sinus est positif, donc $\varphi$ est entre 0° et 180° ; la calculatrice donne $\varphi \approx 53{,}1°$.

**Conclusion.** $x(t) \approx 5\cos(\omega t - 53{,}1°)$ : le capteur mesure une amplitude de 5 µm, et non 7 µm.

:::

```python run
from math import cos, sin, atan2, sqrt, degrees, radians

R = sqrt(3**2 + 4**2)
phi = degrees(atan2(4, 3))
print(f"R = {R:.1f} µm ; φ = {phi:.1f}°")
# contrôle en quelques instants (ωt en degrés)
for wt in (0, 53.1, 90, 200):
    somme = 3 * cos(radians(wt)) + 4 * sin(radians(wt))
    forme = R * cos(radians(wt - phi))
    print(f"ωt = {wt:5.1f}° : somme = {somme:6.3f} ; 5 cos(ωt − φ) = {forme:6.3f}")
```

![Trois courbes dans le temps : en phase, 7 cos ωt (amplitude 7) ; en quadrature, 3 cos ωt + 4 sin ωt (amplitude 5, maximum en ωt ≈ 53,1°) ; en opposition, −cos ωt (amplitude 1)](img/formules-addition-graphe-ex3.svg)

**Sur le graphe.**

- **Tracé.** Les trois courbes viennent de leurs formules, pour $\omega t$ de 0 à 400°.
- **En phase (orange).** $3\cos\omega t + 4\cos\omega t = 7\cos\omega t$ : maximum 7, en $\omega t = 0$.
- **En quadrature (bleu).** $3\cos\omega t + 4\sin\omega t \approx 5\cos(\omega t - 53{,}1°)$ : maximum 5, 53,1° plus tard.
- **En opposition (vert).** $3\cos\omega t - 4\cos\omega t = -\cos\omega t$ : amplitude 1, maximum en 180°.
- **Interprétation.** Les deux sources sont les mêmes ; seul le déphasage change le résultat.

# Ce qu'il faut retenir

- Deux rotations enchaînées :
  - $\boldsymbol{\cos(a + b) = \cos a \cos b - \sin a \sin b}$
  - $\boldsymbol{\sin(a + b) = \sin a \cos b + \cos a \sin b}$
- Duplication :
  - $\boldsymbol{\sin 2a = 2\sin a\cos a}$
  - $\boldsymbol{\cos 2a = \cos^2 a - \sin^2 a}$
- Deux sinusoïdes de même fréquence font une seule sinusoïde :
  - $\boldsymbol{A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)}$
  - $\boldsymbol{R = \sqrt{A^2 + B^2}}$
- Image mentale : le point qui tourne de $a$, puis de $b$.
- En GMP : valeurs exactes d'angles, bielle-manivelle, amplitude et phase des vibrations.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Valeur exacte d'un angle composé | décomposer (15° = 45° − 30°), formule d'addition | Exemple travaillé |
| Passer de $a$ à $2a$ | duplication | Exercice 2 |
| Additionner deux vibrations | $R = \sqrt{A^2 + B^2}$, $\varphi$ par $\cos\varphi = A/R$ | Exercice 3 |
| Contrôler une formule | tester $a = b = 0$ ou $a = b = 45°$ | Pièges classiques |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer des valeurs de cos et sin avec les formules d'addition](https://youtu.be/WcTWAazcXds)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer des valeurs de cos et sin avec les formules de duplication](https://youtu.be/RPtAUl3oLco)
- [Yvan Monka — Formules d'addition et de duplication](https://www.youtube.com/results?search_query=yvan+monka+formules+addition+duplication+trigonom%C3%A9trie)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
