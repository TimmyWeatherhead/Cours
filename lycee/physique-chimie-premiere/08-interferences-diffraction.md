---
id: Timmy-PHY-1RE-IDIF-001
titre: Interférences, diffraction et mesure de longueur d'onde
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, diffraction, fente, interférences, fentes d'Young, interfrange, laser, mesure de longueur d'onde]
ordre: 8
resume: Une fente de largeur a diffracte la lumière : la tache centrale sur un écran à D a pour largeur ℓ = 2Dλ/a (demi-angle θ = λ/a). Deux fentes distantes de d (montage d'Young) produisent des franges brillantes d'interfrange i = λD/d. On en déduit λ = i d/D : c'est la mesure de la longueur d'onde d'un laser.
---

> **Fil rouge 3 (ondes et signaux) et 2 (matière et mesures)** · **Vient de** : [ondes périodiques, v = λ f (1re)](07-ondes-signaux-spectres.md) · [ondes, signaux, lumière (2de)](../physique-chimie-seconde/10-ondes-signaux-lumiere.md) · **Sert à** : [condensateur et signaux RC (1re)](09-electricite-condensateur-rc.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Ondes et signaux » : ondes sinusoïdales, longueur d'onde de la lumière

> **Au-delà du programme** · la diffraction par une fente, les interférences de deux ondes et l'interfrange sont au programme de terminale. Ce chapitre y prépare, à partir de la longueur d'onde vue en première.

**À la fin de ce cours, vous saurez :**

- calculer un interfrange (exercice 1) ;
- calculer l'angle et la largeur d'une tache de diffraction (exercice 2) ;
- mesurer une longueur d'onde (exercices 3 et 7) ;
- calculer la fréquence d'un laser (exercice 4) ;
- choisir une fente et compter des franges (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La diffraction étale la lumière

Quand un faisceau laser traverse une **fente fine** de largeur $a$, la lumière s'étale. Ce n'est plus un fin pinceau, mais une **tache centrale** entourée de lobes latéraux plus faibles, observés sur un écran placé à la distance $D$. Pour les petits angles, le demi-angle de la tache centrale vaut :

$$\theta = \frac{\lambda}{a}$$

et sa largeur totale sur l'écran vaut :

$$\ell = 2\,D\,\theta = \frac{2\,D\,\lambda}{a}$$

Plus la fente est fine, plus la tache est large : la diffraction est d'autant plus visible que $a$ est proche de $\lambda$.

![Laser 633 nm traversant une fente de a = 0,10 mm ; sur l'écran à D = 2,0 m, la tache centrale a pour largeur ℓ = 2Dλ/a = 25,3 mm (θ = λ/a = 6,33 mrad)](img/08-diffraction.svg)

::: facile
Une fente fine étale la lumière.
La tache centrale s'élargit si la fente est fine.
θ = λ / a.
Largeur sur l'écran : ℓ = 2 D λ / a.
:::

## Les interférences de deux fentes d'Young

Si le laser éclaire **deux fentes** très proches, distantes de $d$, les deux ondes diffractées se croisent sur l'écran : là où elles arrivent en phase, on a une frange **brillante**. Là où elles sont en opposition de phase, une frange **sombre**. L'écart entre deux franges brillantes consécutives est l'**interfrange** :

$$i = \frac{\lambda\,D}{d}$$

![Deux fentes distantes de d = 0,25 mm éclairées par un laser 633 nm : sur l'écran à D = 2,0 m, les franges brillantes sont espacées de l'interfrange i = λD/d = 5,06 mm](img/08-young.svg)

::: facile
La lumière passe par 2 fentes très proches.
Les 2 ondes se superposent sur l'écran.
Ensemble, elles donnent une frange brillante.
Opposées, elles donnent une frange sombre.
:::

## Mesurer une longueur d'onde

De $i = \lambda D/d$, on tire $\lambda = i\,d/D$ : mesurer $i$ sur l'écran avec une règle, connaître $d$ et $D$, et l'on obtient $\lambda$. C'est le contrôle qualité du laser de la cellule de palettisation.

::: facile
On mesure la distance entre plusieurs franges.
On divise par le nombre d'intervalles.
On obtient l'interfrange i.
Puis λ = i × d / D donne la longueur d'onde.
:::

> **À retenir** : diffraction : $\theta = \lambda/a$ et $\ell = 2D\theta$ ; interférences : $i = \lambda D/d$, donc $\lambda = i d/D$.

# Les formules

## La diffraction par une fente

$$\theta = \frac{\lambda}{a} \qquad \ell = 2\,D\,\theta = \frac{2\,D\,\lambda}{a}$$

**Ce que cela représente.**

- **Données.** La largeur de fente $a$ (m), la longueur d'onde $\lambda$ (m), la distance écran $D$ (m).
- **Résultat.** Le demi-angle $\theta$ (rad, petits angles) et la largeur de la tache centrale $\ell$ (m).
- **Interprétation.** Laser 633 nm, fente $a = 0{,}10$ mm, $D = 2{,}0$ m : $\theta = 6{,}33 \times 10^{-3}$ rad et $\ell = 2 \times 2{,}0 \times 6{,}33 \times 10^{-3} = 25{,}3$ mm.
- **Unités.** m/m = sans unité (rad) ; m × rad = m ✓.

## L'interfrange des fentes d'Young

$$i = \frac{\lambda\,D}{d} \qquad \text{donc} \qquad \lambda = \frac{i\,d}{D}$$

**Ce que cela représente.**

- **Données.** La distance entre fentes $d$ (m), la distance écran $D$ (m), l'interfrange mesurée $i$ (m).
- **Résultat.** $\lambda$ en m, ou $i$ en m si $\lambda$ est connue.
- **Interprétation.** $\lambda = 633$ nm, $D = 2{,}0$ m, $d = 0{,}25$ mm : $i = 633 \times 10^{-9} \times 2{,}0 / 0{,}25 \times 10^{-3} = 5{,}06$ mm.

::: demonstration La formule de l'interfrange i = λD/d
**Données.** Deux fentes distantes de $d$, éclairées par une onde de longueur d'onde $\lambda$ ; écran à la distance $D$.

**On cherche.** L'interfrange $i$.

**Raisonnement.** Démonstration directe : les franges brillantes sont là où la différence de marche vaut $k\lambda$ ; en petits angles, la différence de marche au point d'abscisse $x$ vaut $\delta \approx d\,x/D$.
**Étape 1, différence de marche.** Au point d'abscisse $x$ sur l'écran, $\delta(x) = d\,x/D$ (approximation des petits angles).

:::: calcul De la différence de marche à l'interfrange
- [4] Frange brillante en $x$ quand $\delta(x) = k\lambda$, soit $d\,x/D = k\lambda$.
- [3] Donc les maxima sont en $x_k = k\,\lambda D/d$.
- [2] L'écart entre deux maxima consécutifs vaut $x_{k+1} - x_k = \lambda D/d$.
- [1] Cet écart est l'interfrange : $i = \lambda D/d$.
::::

**Conclusion.** $i = \dfrac{\lambda D}{d}$, donc $\lambda = \dfrac{i d}{D}$ (mesure de $\lambda$).

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Slit Interference » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/slits.html)
:::

## Le profil d'intensité des interférences

$$I(x) = I_0 \cos^2\!\left(\frac{\pi\,d\,x}{\lambda D}\right)$$

**Ce que cela représente.**

- **Données.** Les mêmes grandeurs que ci-dessus.
- **Résultat.** L'intensité lumineuse en fonction de la position $x$ sur l'écran : maxima en $x = k\,i$, zéros entre deux.
- **Interprétation.** La courbe est périodique de période $i$ : c'est elle qu'on lit sur l'écran pour mesurer $i$.

![Profil d'intensité I(x) = I₀ cos²(π d x / λD) pour λ = 633 nm, d = 0,25 mm, D = 2,0 m : maxima en x = k i, interfrange i = 5,06 mm](img/08-graphe-intensite.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $a$ | largeur de la fente (m) | 0,10 mm = 1,0×10⁻⁴ m |
| $\theta$ | demi-angle de diffraction (rad) | 6,33 mrad |
| $\ell$ | largeur de la tache centrale (m) | 25,3 mm |
| $d$ | distance entre les deux fentes (m) | 0,25 mm |
| $D$ | distance fentes-écran (m) | 2,0 m |
| $i$ | interfrange (m) | 5,06 mm |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ici, l'angle de diffraction $\theta$ s'exprime en **radian** (rad, sans unité dimensionnelle pour les petits angles) et les distances en mètres.

**Exemple — contrôle laser de la cellule de palettisation.** Laser He-Ne $\lambda = 633\,\text{nm}$, fente $a = 0{,}10\,\text{mm}$, écran à $D = 2{,}0\,\text{m}$. Conversions **avant** le calcul : $633\,\text{nm} = 6{,}33 \times 10^{-7}\,\text{m}$ ; $0{,}10\,\text{mm} = 1{,}0 \times 10^{-4}\,\text{m}$. Calcul : $\theta = \lambda/a = 6{,}33 \times 10^{-7}/1{,}0 \times 10^{-4} = 6{,}33 \times 10^{-3}\,\text{rad}$ ; $\ell = 2D\theta = 2 \times 2{,}0 \times 6{,}33 \times 10^{-3} = 2{,}53 \times 10^{-2}\,\text{m} = 25{,}3\,\text{mm}$. **Vérification** en mm : $\ell = 2 \times 2\,000 \times 6{,}33 \times 10^{-3} = 25{,}3\,\text{mm}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\theta = \lambda/a$ | $\lambda$, $a$ en m | $\text{m}/\text{m}$ = sans unité (rad) ✓ |
| $\ell = 2D\theta = 2D\lambda/a$ | $D$ en m, $\theta$ en rad | $\text{m} \times \text{rad} = \text{m}$ ✓ |
| $i = \lambda D/d$ ; $\lambda = i\,d/D$ | $\lambda$, $D$, $d$, $i$ en m | $\text{m} \times \text{m}/\text{m} = \text{m}$ ✓ |
| $I(x) = I_0\cos^2(\pi d x/(\lambda D))$ | $I_0$ en $\text{W/m}^2$, $x$, $d$, $D$, $\lambda$ en m | argument du cosinus sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $\theta = \lambda/a$ exige $\lambda$ et $a$ en mètres (et non en nm et mm). Une donnée arrivée en nm ou en mm se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re ch7 : onde<br/>v = λ f"] --> B["1re ch8 : diffraction<br/>θ = λ/a, i = λD/d"]
    B --> C["Mesure de λ<br/>λ = i d / D"]
    B --> D["Contrôle laser<br/>de la cellule GMP"]
    A --> E["ch9 : signaux RC<br/>périodiques"]
```

Le [chapitre 07](07-ondes-signaux-spectres.md) donnait la relation $v = \lambda f$ ; ce chapitre montre le phénomène qui permet de **mesurer** $\lambda$ précisément : quand deux ondes cohérentes se croisent, leurs interférences dessinent des franges régulières. C'est le principe du contrôle laser de la cellule de palettisation.

# Exemple travaillé

**Laser He-Ne (λ = 633 nm) et montage d'Young : d = 0,25 mm, écran à D = 2,0 m.** Calculer l'interfrange $i$, puis la fréquence du laser.

**Étape 1, l'interfrange.**

$$i = \frac{\lambda D}{d} = \frac{633 \times 10^{-9} \times 2{,}0}{0{,}25 \times 10^{-3}} = \frac{1{,}266 \times 10^{-6}}{2{,}5 \times 10^{-4}} = 5{,}06 \times 10^{-3}\ \text{m} = 5{,}06\ \text{mm}$$

**Étape 2, la fréquence.**

$$f = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{633 \times 10^{-9}} = 4{,}74 \times 10^{14}\ \text{Hz}$$

**Étape 3, vérification graphique.** Sur le profil d'intensité, les maxima sont espacés de $i = 5{,}06$ mm ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam, D, d, c = 633e-9, 2.0, 0.25e-3, 3.00e8
i = lam * D / d
f = c / lam
print("i = lambda.D/d =", fr(i * 1000, 2), "mm  (5,06 mm)")
print("f = c/lambda =", format(f, ".2e").replace(".", ","),
      "Hz  (4,74x10^14 Hz)")
```

![Deux fentes d = 0,25 mm, laser 633 nm, écran à D = 2,0 m : franges brillantes d'interfrange i = 5,06 mm ; profil d'intensité I(x) = I₀ cos²(πdx/λD)](img/08-young.svg)

**Sur le schéma.**

- **Franges.** Les franges brillantes sont espacées de $i = \lambda D/d = 5{,}06$ mm ✓ (étape 1).
- **Lecture.** On mesure $i$ à la règle sur l'écran (par exemple 5 interfranges sur 25,3 mm).
- **Interprétation.** Plus $d$ est petit, plus $i$ est grand : rapprocher les fentes élargit les franges, ce qui rend la mesure plus précise.

# Pièges classiques

> **Piège classique** : confondre interfrange $i$ et largeur de tache de diffraction $\ell$, ou inverser $d$ et $D$. $i = \lambda D/d$ fait intervenir la distance **écran** $D$ au numérateur et l'écart des fentes $d$ au dénominateur. Avec $d$ et $D$ inversés, on trouve $i = 7{,}9 \times 10^{-11}$ m au lieu de 5,06 mm. **Détection** : $i$ doit être de l'ordre du millimètre à mesurer à la règle.

> **Piège n°2** : oublier le facteur 2 dans la largeur de la tache de diffraction. Le demi-angle $\theta = \lambda/a$ donne la **demi**-largeur $D\theta$ ; la largeur totale vaut $\ell = 2D\theta = 2D\lambda/a$. Oublier le 2 divise la largeur par 2 (12,7 mm au lieu de 25,3 mm). **Détection** : la tache centrale s'étend de $-D\theta$ à $+D\theta$.

> **Piège n°3** : mesurer $\lambda$ avec des unités mélangées. Dans $\lambda = i d/D$, tout doit être en **mètres** (ou tout en mm) : avec $i = 5{,}06$ mm, $d = 0{,}25$ mm et $D = 2\,000$ mm, $\lambda = 6{,}33 \times 10^{-4}$ mm = 633 nm ✓. Avec $D = 2{,}0$ m et $i$ en mm, on trouve une valeur fausse d'un facteur 1000. **Détection** : convertir toutes les longueurs dans la même unité avant le calcul.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Interfrange d'un montage d'Young

**Difficulté : 1/5**

Laser $\lambda = 633$ nm, fentes $d = 0{,}25$ mm, écran à $D = 2{,}0$ m. Calculer l'interfrange $i$.

**Solution**

$$i = \frac{\lambda D}{d} = 5{,}06\ \text{mm}$$

::: demonstration
**Données.** $\lambda = 633$ nm ; $d = 0{,}25$ mm ; $D = 2{,}0$ m.

**On cherche.** $i$.

**Raisonnement.** Démonstration directe : $i = \lambda D/d$.

**Conclusion.** $i = 5{,}06$ mm. Unités : m × m / m = m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam, D, d = 633e-9, 2.0, 0.25e-3
i = lam * D / d
print("i = lambda.D/d =", fr(i * 1000, 2), "mm  (5,06 mm)")
```

## Exercice 2 — Diffraction : angle et largeur de tache

**Difficulté : 2/5**

Laser $\lambda = 633$ nm, fente $a = 0{,}10$ mm, écran à $D = 2{,}0$ m. Calculer le demi-angle $\theta$ (en mrad) et la largeur $\ell$ de la tache centrale.

**Solution**

$$\theta = \frac{\lambda}{a} = \frac{633 \times 10^{-9}}{0{,}10 \times 10^{-3}} = 6{,}33 \times 10^{-3}\ \text{rad} = 6{,}33\ \text{mrad}$$

$$\ell = 2D\theta = 2 \times 2{,}0 \times 6{,}33 \times 10^{-3} = 25{,}3 \times 10^{-3}\ \text{m} = 25{,}3\ \text{mm}$$

::: demonstration
**Données.** $\lambda = 633$ nm ; $a = 0{,}10$ mm ; $D = 2{,}0$ m.

**On cherche.** $\theta$ et $\ell$.

**Raisonnement.** Démonstration directe : $\theta = \lambda/a$, $\ell = 2D\theta$.

**Conclusion.** $\theta = 6{,}33$ mrad ; $\ell = 25{,}3$ mm.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam, a, D = 633e-9, 0.10e-3, 2.0
theta = lam / a
ell = 2 * D * theta
print("theta = lambda/a =", fr(theta * 1000, 2), "mrad  (6,33 mrad)")
print("ell = 2 D theta =", fr(ell * 1000, 1), "mm  (25,3 mm)")
```

## Exercice 3 — Mesure de λ par les interférences

**Difficulté : 3/5**

Sur un montage d'Young ($d = 0{,}25$ mm, $D = 2{,}0$ m), on mesure 5 interfranges sur 25,3 mm. En déduire la longueur d'onde du laser.

**Solution**

$i = 25{,}3/5 = 5{,}06$ mm, puis :

$$\lambda = \frac{i\,d}{D} = \frac{5{,}06 \times 10^{-3} \times 0{,}25 \times 10^{-3}}{2{,}0} = 6{,}33 \times 10^{-7}\ \text{m} = 633\ \text{nm}$$

C'est bien le laser He-Ne.

::: demonstration
**Données.** 5 i = 25,3 mm ; $d = 0{,}25$ mm ; $D = 2{,}0$ m.

**On cherche.** $\lambda$.

**Raisonnement.** Démonstration directe : $i = 25{,}3/5$, puis $\lambda = i d/D$.

**Conclusion.** $\lambda = 633$ nm. Unités : m × m / m = m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

i = 25.3e-3 / 5
d, D = 0.25e-3, 2.0
lam = i * d / D
print("i = 25,3/5 =", fr(i * 1000, 2), "mm ;  lambda = i.d/D =",
      fr(lam * 1e9, 1), "nm  (633 nm)")
```

## Exercice 4 — Fréquence du laser

**Difficulté : 3/5**

Calculer la fréquence du laser He-Ne ($\lambda = 633$ nm) : $f = c/\lambda$. ($c = 3{,}00 \times 10^{8}$ m/s)

**Solution**

$$f = \frac{3{,}00 \times 10^{8}}{633 \times 10^{-9}} = 4{,}74 \times 10^{14}\ \text{Hz}$$

::: demonstration
**Données.** $\lambda = 633$ nm ; $c = 3{,}00 \times 10^{8}$ m/s.

**On cherche.** $f$.

**Raisonnement.** Démonstration directe : dans le vide, $c = \lambda f$.

**Conclusion.** $f = 4{,}74 \times 10^{14}$ Hz.
:::

```python run
c, lam = 3.00e8, 633e-9
print("f = c/lambda =", format(c / lam, ".2e").replace(".", ","),
      "Hz  (4,74x10^14 Hz)")
```

## Exercice 5 — Quelle fente pour un angle donné ?

**Difficulté : 4/5**

On veut une diffraction avec un demi-angle $\theta = 1°$ pour un laser $\lambda = 633$ nm. Quelle largeur de fente $a$ faut-il ? ($1° = 0{,}01745$ rad)

**Solution**

$$a = \frac{\lambda}{\theta} = \frac{633 \times 10^{-9}}{0{,}01745} = 3{,}63 \times 10^{-5}\ \text{m} = 36\ \mu\text{m}$$

C'est une fente très fine (fabrication par dépôt ou fente réglable de précision).

::: demonstration
**Données.** $\lambda = 633$ nm ; $\theta = 1° = 0{,}01745$ rad.

**On cherche.** $a$.

**Raisonnement.** Démonstration directe : de $\theta = \lambda/a$, on isole $a = \lambda/\theta$.

**Conclusion.** $a = 36$ µm.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam, theta = 633e-9, math.radians(1)
a = lam / theta
print("a = lambda/theta =", fr(a * 1e6, 1), "µm  (36 µm)")
```

## Exercice 6 — Nombre de franges brillantes

**Difficulté : 4/5**

Sur un montage d'Young avec $i = 5{,}06$ mm, combien de maxima brillants observe-t-on entre $x = 0$ et $x = 20$ mm ?

**Solution**

Les maxima sont en $x_k = k\,i$ : $k = 0$ (0 mm), 1 (5,06 mm), 2 (10,1 mm), 3 (15,2 mm) ; le suivant serait à 20,3 mm > 20 mm. Il y a donc **4 maxima brillants** (en comptant la frange centrale $k = 0$).

::: demonstration
**Données.** $i = 5{,}06$ mm ; intervalle [0 ; 20 mm].

**On cherche.** Le nombre de maxima.

**Raisonnement.** Démonstration directe : $x_k = k i \leq 20$ mm, donc $k \leq 20/5{,}06 = 3{,}95$, soit $k = 0, 1, 2, 3$.

**Conclusion.** 4 maxima brillants.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

i, xmax = 5.06, 20.0
kmax = int(xmax / i)
print("k max =", fr(xmax / i, 2), "-> k = 0..", kmax, " soit", kmax + 1,
      "maxima brillants")
```

## Exercice 7 — Contrôler le laser de la cellule de palettisation (exercice pivot : mesure optique en atelier)

**Difficulté : 5/5**

Pour le contrôle qualité, on mesure la longueur d'onde du laser de la cellule de palettisation par diffraction. La fente a une largeur $a = 0{,}20$ mm et l'écran est à $D = 1{,}50$ m. La tache centrale mesurée a pour largeur $\ell = 9{,}5$ mm.

![Laser de la cellule, fente a = 0,20 mm, écran à D = 1,50 m : tache centrale ℓ = 9,5 mm ; λ = a ℓ/(2D) = 633 nm, c'est bien un He-Ne, réglage validé](img/08-pivot-mesure.svg)

**Rappel.** La célérité de la lumière dans le vide vaut $c = \lambda f$ ([ondes périodiques, chapitre 07](07-ondes-signaux-spectres.md)) ; la diffraction par une fente donne $\ell = 2D\lambda/a$ (ce chapitre). Le laser He-Ne de référence a $\lambda_0 = 633$ nm.

1. Calculer la longueur d'onde $\lambda$ du laser de la cellule.
2. Calculer sa fréquence $f = c/\lambda$.
3. Décision : le cahier des charges exige un laser entre 620 nm et 650 nm. Le laser est-il conforme ?

**Solution**

1. **Longueur d'onde.** De $\ell = 2D\lambda/a$, on tire :

$$\lambda = \frac{a\,\ell}{2D} = \frac{0{,}20 \times 10^{-3} \times 9{,}5 \times 10^{-3}}{2 \times 1{,}50} = \frac{1{,}9 \times 10^{-6}}{3{,}0} = 6{,}33 \times 10^{-7}\ \text{m} = 633\ \text{nm}$$

2. **Fréquence.**

$$f = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{6{,}33 \times 10^{-7}} = 4{,}74 \times 10^{14}\ \text{Hz}$$

3. **Décision.** $620\ \text{nm} \leq 633\ \text{nm} \leq 650\ \text{nm}$ ✓ : **le laser est conforme**, c'est bien un He-Ne.

::: demonstration
**Données.** $a = 0{,}20$ mm ; $D = 1{,}50$ m ; $\ell = 9{,}5$ mm ; $c = 3{,}00 \times 10^{8}$ m/s ; cahier des charges [620 ; 650] nm.

**On cherche.** $\lambda$, $f$, et la décision.

**Raisonnement.** Démonstration directe : $\lambda = a\ell/(2D)$, $f = c/\lambda$, comparaison à l'intervalle.
**Étape 1, longueur d'onde.** $\lambda = 6{,}33 \times 10^{-7}$ m = 633 nm.
**Étape 2, fréquence.** $f = 4{,}74 \times 10^{14}$ Hz.
**Étape 3, décision.** 633 nm ∈ [620 ; 650] nm : conforme.

**Conclusion.** $\lambda = 633$ nm ; $f = 4{,}74 \times 10^{14}$ Hz ; laser conforme. Unités : m, Hz ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Slit Interference » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/slits.html)
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

a, D, ell, c = 0.20e-3, 1.50, 9.5e-3, 3.00e8
lam = a * ell / (2 * D)
f = c / lam
print("lambda = a.l/(2D) =", fr(lam * 1e9, 1), "nm  (633 nm)")
print("f = c/lambda =", format(f, ".2e").replace(".", ","),
      "Hz  (4,74x10^14 Hz)")
print("620 <= 633 <= 650 -> laser conforme")
```

**Sur le schéma.**

- **Interprétation.** La tache centrale mesurée $\ell = 9{,}5$ mm, avec $a = 0{,}20$ mm et $D = 1{,}50$ m, redonne $\lambda = 633$ nm : le laser de la cellule est conforme au cahier des charges.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. La fente devient plus fine. Que fait la tache centrale ?
2. Qu'est-ce que l'interfrange ?
3. Comment mesurer l'interfrange avec précision ?
4. Quand une frange est-elle brillante ?
5. On éloigne l'écran. Que devient l'interfrange ?

**Solution**

1. Elle s'élargit : $\theta = \lambda/a$. À revoir : [La diffraction étale la lumière](#la-diffraction-etale-la-lumiere).
2. La distance entre deux franges brillantes voisines. À revoir : [Les interférences de deux fentes d'Young](#les-interferences-de-deux-fentes-d-young).
3. On mesure plusieurs interfranges d'un coup, puis on divise. À revoir : [Exercice 3 — Mesure de λ par les interférences](#exercice-3-mesure-de-par-les-interferences).
4. Quand la différence de marche vaut un nombre entier de longueurs d'onde. À revoir : [L'interfrange des fentes d'Young](#l-interfrange-des-fentes-d-young).
5. Il augmente : $i = \lambda D/d$. À revoir : [L'interfrange des fentes d'Young](#l-interfrange-des-fentes-d-young).

## L'essentiel

- Diffraction par une fente de largeur $a$ :
  - $\boldsymbol{\theta = \dfrac{\lambda}{a} \qquad \ell = 2\,D\,\theta = \dfrac{2D\lambda}{a}}$
- Interférences de deux fentes distantes de $d$ :
  - $\boldsymbol{i = \dfrac{\lambda D}{d} \qquad \lambda = \dfrac{i\,d}{D}}$
- Profil d'intensité : $I(x) = I_0 \cos^2(\pi d x/\lambda D)$, périodique de période $i$.
- Plus la fente est fine, plus la figure de diffraction s'étale.
- Image mentale : la tache centrale de diffraction, et les franges régulières d'Young qu'on mesure à la règle.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Interfrange (Young) | $i = \lambda D / d$ | Exemple, ex. 1 |
| Demi-angle de diffraction | $\theta = \lambda/a$ | Exercice 2 |
| Largeur de la tache centrale | $\ell = 2D\lambda/a$ | Exercice 2 |
| Mesurer λ (Young) | $\lambda = i d / D$ | Exercice 3 |
| Mesurer λ (diffraction) | $\lambda = a\ell/(2D)$ | Exercice 7 (pivot) |
| Fréquence d'un laser | $f = c/\lambda$ | Exercice 4 |
| Fente pour un angle θ | $a = \lambda/\theta$ | Exercice 5 |
| Nombre de maxima sur [0 ; x] | $k \leq x/i$ | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : diffraction, interférences et interfrange.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Fraunhofer Single Slit Diffraction » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/sinslit.html) : diffraction par une fente.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Slit Interference » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/slits.html) : interférences de deux fentes.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Spectral Colors » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/vision/specol.html) : longueurs d'onde du spectre visible.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — diffraction par une fente et interférences d'Young, interfrange i = λD/d](https://www.youtube.com/results?search_query=diffraction+fente+interf%C3%A9rences+Young+interfrange+i%3D%CE%BBD%2Fd)
- [YouTube — mesure de la longueur d'onde d'un laser](https://www.youtube.com/results?search_query=mesure+longueur+d%27onde+laser+fente+diffraction)
- [Ondes, signaux, lumière — cours de 2de](../physique-chimie-seconde/10-ondes-signaux-lumiere.md)
