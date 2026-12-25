---
id: Timmy-PHY-1RE-OSIG-001
titre: Ondes périodiques, son, lumière et spectres
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, onde périodique, fréquence, longueur d'onde, célérité, son, niveau sonore, décibel, lumière, spectre, spectroscopie]
ordre: 7
resume: Une onde périodique avance à la célérité v = λ × f (longueur d'onde × fréquence). Le son se mesure par son intensité I (W/m²) et son niveau sonore L = 10 log(I/I₀) en décibels. La lumière visible s'étend de 400 à 800 nm ; dans un milieu d'indice n, v = c/n et λ = λ₀/n. Les spectres d'émission (raies) et d'absorption (raies noires) identifient les éléments chimiques.
---

> **Fil rouge 2 (ondes et signaux)** · **Vient de** : [ondes, signaux, lumière (2de)](../physique-chimie-seconde/10-ondes-signaux-lumiere.md) · [mouvement et vitesse (2de)](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md) · **Sert à** : [interférences et diffraction : mesure de longueur d'onde (1re)](08-interferences-diffraction.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Ondes et signaux » : onde périodique, onde sinusoïdale, période, longueur d'onde, relation entre période, longueur d'onde et célérité, longueur d'onde et fréquence de la lumière

> **Au-delà du programme** · l'intensité sonore et le niveau en décibels sont au programme de terminale. L'indice de réfraction et les spectres de raies ont été vus en seconde.

**À la fin de ce cours, vous saurez :**

- passer de la période à la fréquence (exercice 1) ;
- calculer une longueur d'onde (exercice 2) ;
- passer d'une intensité sonore à un niveau en décibels (exercices 3 et 6) ;
- étudier la lumière dans le verre ou une raie spectrale (exercices 4 et 5) ;
- mesurer une distance avec un écho (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une onde périodique se propage sans déplacer de matière

Une onde (son, lumière, vague) transporte de l'énergie **sans** transporter de matière : le milieu oscille sur place pendant que l'onde avance.

Si l'onde est **périodique**, elle se répète identique à elle-même au bout d'une **période** $T$ (en s), et sur une **longueur d'onde** $\lambda$ (en m). La **fréquence** $f = 1/T$ (en hertz, Hz) et la **célérité** $v$ (m/s) sont liées par :

$$v = \frac{\lambda}{T} = \lambda \times f$$

![Onde sinusoïdale : deux crêtes sont distantes de λ = 0,780 m ; une période T = 2,27 ms sépare deux passages identiques (f = 440 Hz). v = λ × f = 343 m/s](img/07-onde-lambda.svg)

::: facile
Une onde transporte de l'énergie.
Elle avance à la célérité v.
Elle se répète tous les λ mètres.
La fréquence f = 1/T compte les périodes par seconde.
v = λ × f.
:::

## Le son : une onde de pression, mesurée en décibels

Le son est une onde mécanique (il a besoin d'un milieu matériel). Son **intensité** $I$ (en W/m²) mesure l'énergie qui traverse 1 m² par seconde. L'oreille perçoit sur une échelle logarithmique : le **niveau d'intensité sonore** :

$$L = 10 \times \log\frac{I}{I_0} \qquad I_0 = 10^{-12}\ \text{W/m}^2 \ \text{(seuil d'audibilité)}$$

$L$ s'exprime en **décibels** (dB).

![Échelle des niveaux sonores de 0 à 120 dB : chuchotement 30 dB, conversation 60 dB, convoyeur 80 dB (I = 10⁻⁴ W/m²), sirène 100 dB, seuil de douleur 120 dB. L = 10 log(I/I₀)](img/07-niveau-sonore.svg)

::: facile
Le son est une vibration de l'air.
Son niveau se mesure en décibels (dB).
+10 dB : l'intensité est multipliée par 10.
+3 dB : elle est multipliée par 2.
:::

## La lumière : une onde électromagnétique, caractérisée par son spectre

La lumière est une onde électromagnétique qui se propage dans le vide à $c = 3{,}00 \times 10^{8}$ m/s. Le spectre **visible** s'étend de 400 nm (violet) à 800 nm (rouge).

Dans un milieu transparent d'**indice de réfraction** $n$, la lumière ralentit : $v = c/n$ et sa longueur d'onde devient $\lambda = \lambda_0/n$. Les atomes émettent ou absorbent des **raies** caractéristiques : le spectre d'émission montre des raies colorées, le spectre d'absorption des raies noires sur fond continu.

![Spectre visible de 400 à 800 nm avec la raie jaune du sodium à 589 nm ; en dessous, un spectre d'absorption avec des raies noires à 486 et 656 nm](img/07-spectre.svg)

::: facile
La lumière est une onde très rapide.
Sa longueur d'onde donne sa couleur.
Le violet est vers 400 nm, le rouge vers 800 nm.
Un prisme sépare les couleurs : on voit un spectre.
:::

> **À retenir** : $v = \lambda f$ pour toute onde ; $L = 10\log(I/I_0)$ pour le son ; la lumière va à $c/n$ dans un milieu d'indice $n$, et chaque élément a son spectre de raies.

# Les formules

## Fréquence, période, longueur d'onde, célérité

$$f = \frac{1}{T} \qquad v = \frac{\lambda}{T} = \lambda \, f$$

**Ce que cela représente.**

- **Données.** La période $T$ (s) ou la fréquence $f$ (Hz), la longueur d'onde $\lambda$ (m).
- **Résultat.** $v$ en m/s.
- **Interprétation.** Un diapason de 440 Hz dans l'air ($v = 343$ m/s à 20 °C) a pour longueur d'onde $\lambda = v/f = 343/440 = 0{,}780$ m.
- **Unités.** Hz = s⁻¹ ; m × Hz = m/s ✓.

## Le niveau d'intensité sonore

$$L = 10 \times \log\frac{I}{I_0} \qquad \text{soit} \qquad I = I_0 \times 10^{L/10} \qquad I_0 = 10^{-12}\ \text{W/m}^2$$

**Ce que cela représente.**

- **Données.** L'intensité acoustique $I$ (W/m²).
- **Résultat.** $L$ en dB.
- **Interprétation.** Pour $I = 10^{-5}$ W/m² : $L = 10 \log(10^{7}) = 70$ dB. Doubler l'intensité ajoute 3 dB ($10\log 2 \approx 3$) : ce sont les intensités qui s'ajoutent, pas les dB.
- **Unités.** W/m² pour I ; dB (sans unité) pour L.

::: demonstration Le niveau sonore de deux sources identiques
**Données.** Deux sources de même intensité $I$ ; $I_0 = 10^{-12}\ \text{W/m}^2$.

**On cherche.** Le niveau $L_{tot}$ des deux sources réunies.

**Raisonnement.** Démonstration directe : les intensités s'ajoutent, puis on applique la formule des dB.
**Étape 1, intensité totale.** $I_{tot} = 2I$.

:::: calcul Niveau de deux sources identiques
- [4] $L_{tot} = 10 \log(I_{tot}/I_0) = 10 \log(2I/I_0)$.
- [3] $= 10 \log 2 + 10 \log(I/I_0)$.
- [2] $= 10 \log 2 + L$.
- [1] $L_{tot} = L + 3{,}0$ dB (car $10\log 2 = 3{,}01$).
::::

**Conclusion.** Deux sources identiques donnent $L + 3$ dB, pas $2L$ : on n'additionne pas des décibels.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Decibels » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html)
:::

## La lumière dans un milieu d'indice n

$$v = \frac{c}{n} \qquad \lambda = \frac{\lambda_0}{n} \qquad f = \frac{c}{\lambda_0} = \frac{v}{\lambda}$$

**Ce que cela représente.**

- **Données.** L'indice de réfraction $n \geq 1$ du milieu, la longueur d'onde dans le vide $\lambda_0$.
- **Résultat.** La célérité $v$ et la longueur d'onde $\lambda$ dans le milieu ; la fréquence $f$ ne change pas.
- **Interprétation.** Un laser He-Ne ($\lambda_0 = 633$ nm) dans du verre ($n = 1{,}5$) : $v = 2{,}00 \times 10^{8}$ m/s et $\lambda = 633/1{,}5 = 422$ nm (le laser reste rouge car $f$ ne change pas, l'œil voit dans l'air).
- **Unités.** m/s, m, Hz ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $T$, $f$ | période (s), fréquence (Hz) | 25 µs et 40 kHz pour les ultrasons |
| $\lambda$ | longueur d'onde (m) | 0,780 m pour un son de 440 Hz |
| $v$ | célérité (m/s) | 343 m/s (son), c = 3,0×10⁸ m/s (lumière) |
| $I$, $L$ | intensité sonore (W/m²), niveau (dB) | 80 dB pour le convoyeur |
| $n$ | indice de réfraction | 1,5 pour le verre |
| $\lambda_0$ | longueur d'onde dans le vide (m) | 633 nm pour le laser He-Ne |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Unités dérivées utiles ici : le **hertz** $1\,\text{Hz} = 1\,\text{s}^{-1}$ (fréquence) et le **watt** $1\,\text{W} = 1\,\text{J/s}$ (puissance acoustique ou lumineuse) ; le décibel (dB) est hors SI.

**Exemple — le capteur à ultrasons du robot à ventouses émet à 40 kHz avec une période de 25 µs.** Conversions **avant** le calcul : $40\,\text{kHz} = 4{,}0 \times 10^{4}\,\text{Hz} = 4{,}0 \times 10^{4}\,\text{s}^{-1}$ ; $25\,\text{µs} = 25 \times 10^{-6}\,\text{s}$. **Vérification** : $f = 1/T = 1/(25 \times 10^{-6}) = 4{,}0 \times 10^{4}\,\text{s}^{-1} = 40\,\text{kHz}$ ✓. Longueur d'onde dans l'air ($v = 343\,\text{m/s}$) : $\lambda = v/f = 343/(4{,}0 \times 10^{4}) = 8{,}6 \times 10^{-3}\,\text{m} = 8{,}6\,\text{mm}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $f = 1/T$ ; $v = \lambda/T = \lambda f$ | $T$ en s, $f$ en Hz, $\lambda$ en m, $v$ en m/s | $1/\text{s} = \text{s}^{-1} = \text{Hz}$ ; $\text{m} \times \text{s}^{-1} = \text{m/s}$ ✓ |
| $L = 10\,\log(I/I_0)$ avec $I_0 = 10^{-12}\,\text{W/m}^2$ | $I$, $I_0$ en $\text{W/m}^2$ | rapport sans unité ; $L$ en dB (hors SI) ✓ |
| $v = c/n$ ; $\lambda = \lambda_0/n$ | $c$, $v$ en m/s, $\lambda$ en m, $n$ sans unité | $\text{m/s}$ ; $\text{m}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $v = \lambda f$ exige $\lambda$ en mètres et $f$ en hertz pour un résultat en m/s. Une donnée arrivée en nm, en µs ou en kHz se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : ondes, signaux<br/>lumière"] --> B["1re : onde périodique<br/>v = λ f, L en dB"]
    B --> C["ch8 : interférences<br/>et diffraction"]
    B --> D["Capteurs à ultrasons<br/>d = v Δt/2"]
    B --> E["Spectroscopie<br/>identification des éléments"]
```

En seconde, vous avez vu qu'un signal se propage à une vitesse finie et que la lumière blanche se décompose en couleurs ([cours de 2de](../physique-chimie-seconde/10-ondes-signaux-lumiere.md)). Ce chapitre pose les grandeurs quantitatives : période, fréquence, longueur d'onde, célérité, niveau sonore.

Ce cours sert au [chapitre 08](08-interferences-diffraction.md) : quand deux ondes de même longueur d'onde se croisent, elles interfèrent — c'est ainsi qu'on mesure précisément un $\lambda$ avec un laser.

# Exemple travaillé

**Un diapason émet un son de fréquence f = 440 Hz. La célérité du son dans l'air est v = 343 m/s.** Calculer la longueur d'onde. **Le convoyeur de la cellule émet un niveau sonore L = 80 dB.** Calculer son intensité I.

**Étape 1, la longueur d'onde.**

$$\lambda = \frac{v}{f} = \frac{343}{440} = 0{,}7795 \approx 0{,}780\ \text{m}$$

**Étape 2, l'intensité du convoyeur.** De $L = 10\log(I/I_0)$, on tire $I = I_0 \times 10^{L/10}$ :

$$I = 10^{-12} \times 10^{80/10} = 10^{-12} \times 10^{8} = 10^{-4}\ \text{W/m}^2$$

**Étape 3, vérification.** À 80 dB, $L = 10 \log(10^{-4}/10^{-12}) = 10 \log(10^{8}) = 80$ dB ✓.

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

v, f = 343.0, 440.0
lam = v / f
I0 = 1e-12
L = 80.0
I = I0 * 10 ** (L / 10)
print("lambda = v/f =", fr(lam, 4), "m  (0,780 m)")
print("I = I0 x 10^(L/10) = 10^-12 x 10^8 =",
      format(I, ".0e").replace("e-0", "x10^-"), "W/m2")
print("verif : L = 10 log(I/I0) =", fr(10 * math.log10(I / I0), 1), "dB")
```

![Onde sinusoïdale de longueur d'onde λ = 0,780 m ; échelle des niveaux sonores : le convoyeur à 80 dB correspond à I = 10⁻⁴ W/m²](img/07-onde-lambda.svg)

**Sur le dessin.** La longueur d'onde se lit entre deux crêtes : $\lambda = 0{,}780$ m, et $v = \lambda f = 0{,}780 \times 440 = 343$ m/s ✓ (étape 1).

# Pièges classiques

> **Piège classique** : confondre fréquence et période, ou oublier d'inverser. $f = 1/T$ : pour $T = 20$ ms = 0,020 s, $f = 1/0{,}020 = 50$ Hz (pas 0,02 Hz). **Détection** : convertir T en secondes avant de calculer f.

> **Piège n°2** : additionner des décibels comme des nombres. Deux convoyeurs à 80 dB ne font pas 160 dB : les intensités s'ajoutent ($2 \times 10^{-4}$ W/m²), donc $L = 10\log(2 \times 10^{8}) = 83$ dB. **Détection** : repasser par les intensités (W/m²) avant de reconvertir en dB.

> **Piège n°3** : croire que la lumière change de fréquence en changeant de milieu. C'est la **célérité** et la **longueur d'onde** qui changent ($v = c/n$, $\lambda = \lambda_0/n$) ; la fréquence $f$ reste la même (elle est imposée par la source). **Détection** : $f = c/\lambda_0 = v/\lambda$ dans tous les milieux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fréquence et période

**Difficulté : 1/5**

Un signal a pour période $T = 20$ ms. Calculer sa fréquence $f$.

**Solution**

$$f = \frac{1}{T} = \frac{1}{0{,}020} = 50\ \text{Hz}$$

::: demonstration
**Données.** $T = 20$ ms = 0,020 s.

**On cherche.** $f$.

**Raisonnement.** Démonstration directe : $f = 1/T$.

**Conclusion.** $f = 50$ Hz. Unités : s⁻¹ = Hz ✓.
:::

```python run
T = 20e-3
print("f = 1/T = 1/0,020 =", 1 / T, "Hz  (50 Hz)")
```

## Exercice 2 — Longueur d'onde d'un son

**Difficulté : 2/5**

Un ultrason de fréquence $f = 40$ kHz se propage dans l'air à $v = 343$ m/s. Calculer sa longueur d'onde $\lambda$ (en mm).

**Solution**

$$\lambda = \frac{v}{f} = \frac{343}{40\,000} = 8{,}58 \times 10^{-3}\ \text{m} = 8{,}6\ \text{mm}$$

::: demonstration
**Données.** $v = 343$ m/s ; $f = 40$ kHz = 40 000 Hz.

**On cherche.** $\lambda$.

**Raisonnement.** Démonstration directe : $v = \lambda f$.

**Conclusion.** $\lambda = 8{,}6$ mm. Unités : (m/s)/Hz = m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

v, f = 343.0, 40000.0
lam = v / f
print("lambda = v/f =", fr(lam * 1000, 2), "mm  (8,6 mm)")
```

## Exercice 3 — Niveau sonore et intensité

**Difficulté : 3/5**

1. Calculer le niveau sonore $L$ d'une source d'intensité $I = 10^{-5}$ W/m².
2. Quelle intensité $I$ correspond à $L = 100$ dB ?

**Solution**

1. $L = 10 \log(10^{-5}/10^{-12}) = 10 \log(10^{7}) = 70$ dB.
2. $I = I_0 \times 10^{L/10} = 10^{-12} \times 10^{10} = 10^{-2}$ W/m².

::: demonstration
**Données.** $I_0 = 10^{-12}$ W/m² ; puis $L = 100$ dB.

**On cherche.** $L$ puis $I$.

**Raisonnement.** Démonstration directe : $L = 10\log(I/I_0)$ et $I = I_0 10^{L/10}$.

**Conclusion.** $L = 70$ dB ; $I = 10^{-2}$ W/m² à 100 dB.
:::

```python run
import math
I0 = 1e-12
L1 = 10 * math.log10(1e-5 / I0)
I2 = I0 * 10 ** (100 / 10)
print("L = 10 log(1e-5/1e-12) =", L1, "dB  (70 dB)")
print("I a 100 dB = 1e-12 x 10^10 =", format(I2, ".0e"), "W/m2  (1e-2 W/m2)")
```

## Exercice 4 — Lumière dans le verre

**Difficulté : 3/5**

Un laser He-Ne a pour longueur d'onde dans le vide $\lambda_0 = 633$ nm. Le verre a pour indice $n = 1{,}5$. Calculer la célérité $v$ et la longueur d'onde $\lambda$ dans le verre. ($c = 3{,}00 \times 10^{8}$ m/s)

**Solution**

$$v = \frac{c}{n} = \frac{3{,}00 \times 10^{8}}{1{,}5} = 2{,}00 \times 10^{8}\ \text{m/s} \qquad \lambda = \frac{\lambda_0}{n} = \frac{633}{1{,}5} = 422\ \text{nm}$$

La fréquence ne change pas : $f = c/\lambda_0 = 3{,}00 \times 10^{8}/633 \times 10^{-9} = 4{,}74 \times 10^{14}$ Hz.

::: demonstration
**Données.** $\lambda_0 = 633$ nm ; $n = 1{,}5$ ; $c = 3{,}00 \times 10^{8}$ m/s.

**On cherche.** $v$ et $\lambda$.

**Raisonnement.** Démonstration directe : $v = c/n$ et $\lambda = \lambda_0/n$ (f constante).

**Conclusion.** $v = 2{,}00 \times 10^{8}$ m/s ; $\lambda = 422$ nm. Unités : m/s, m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

c, n, lam0 = 3.00e8, 1.5, 633e-9
v = c / n
lam = lam0 / n
f = c / lam0
print("v = c/n =", fr(v, 3), "m/s  (2,00x10^8 m/s)")
print("lambda = lam0/n =", fr(lam * 1e9, 0), "nm  (422 nm) ;  f =",
      format(f, ".2e").replace(".", ","), "Hz (inchangee)")
```

## Exercice 5 — Fréquence d'une raie spectrale

**Difficulté : 4/5**

Une raie rouge du spectre de l'hydrogène a pour longueur d'onde $\lambda = 656$ nm (dans le vide). Calculer sa fréquence $f = c/\lambda$. À quelle couleur correspond-elle ?

**Solution**

$$f = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{656 \times 10^{-9}} = 4{,}57 \times 10^{14}\ \text{Hz}$$

656 nm est dans le rouge (proche de 700 nm) : c'est la raie Hα de l'hydrogène (raie d'émission, ou noire en absorption).

::: demonstration
**Données.** $\lambda = 656$ nm ; $c = 3{,}00 \times 10^{8}$ m/s.

**On cherche.** $f$.

**Raisonnement.** Démonstration directe : $f = c/\lambda$.

**Conclusion.** $f = 4{,}57 \times 10^{14}$ Hz ; couleur rouge. Unités : (m/s)/m = Hz ✓.
:::

```python run
c, lam = 3.00e8, 656e-9
f = c / lam
print("f = c/lambda =", format(f, ".2e").replace(".", ","),
      "Hz  (4,57x10^14 Hz, raie rouge H-alpha)")
```

## Exercice 6 — Deux convoyeurs identiques

**Difficulté : 4/5**

Deux convoyeurs identiques émettent chacun $L = 80$ dB. Quel est le niveau sonore total $L_{tot}$ ? (On rappelle que ce sont les intensités qui s'ajoutent.)

**Solution**

Chaque convoyeur : $I = I_0 \times 10^{8} = 10^{-4}$ W/m². À deux : $I_{tot} = 2 \times 10^{-4}$ W/m², donc

$$L_{tot} = 10 \log\frac{2 \times 10^{-4}}{10^{-12}} = 10 \log(2 \times 10^{8}) = 80 + 10\log 2 = 80 + 3{,}0 = 83\ \text{dB}$$

::: demonstration
**Données.** $L = 80$ dB par source ; $I_0 = 10^{-12}$ W/m².

**On cherche.** $L_{tot}$.

**Raisonnement.** Démonstration directe : $I = I_0 10^{L/10}$, $I_{tot} = 2I$, $L_{tot} = 10\log(I_{tot}/I_0)$.

**Conclusion.** $L_{tot} = 83$ dB (et non 160 dB). Unités : dB ✓.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

I0 = 1e-12
I = I0 * 10 ** (80 / 10)
L_tot = 10 * math.log10(2 * I / I0)
print("I par convoyeur =", format(I, ".0e"), "W/m2 ;  L_tot = 10 log(2I/I0) =",
      fr(L_tot, 1), "dB  (83 dB)")
```

## Exercice 7 — Le capteur à ultrasons du robot à ventouses (exercice pivot : mesure de distance par onde)

**Difficulté : 5/5**

Le robot à ventouses de la cellule de palettisation est équipé d'un capteur à **ultrasons** de fréquence $f = 40$ kHz. Il envoie une salve, mesure le temps $\Delta t = 5{,}8$ ms de l'aller-retour de l'écho sur la caisse, et décide : si la distance $d < 0{,}80$ m, il ralentit.

![1. Le robot à ventouses et son capteur à ultrasons (40 kHz) visent la caisse. 2. Le calcul : λ = 8,6 mm, d = v Δt/2 = 343 × 5,8×10⁻³ / 2 = 1,0 m > 0,80 m, le robot avance à vitesse normale](img/07-pivot-capteur.svg)

**Rappel.** La distance parcourue à vitesse constante vaut $d = v \times t$ ([mouvement et vitesse, cours de 2de](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md)) ; ici le trajet est un **aller-retour**, donc la distance robot-caisse vaut $d = v\,\Delta t / 2$. La célérité du son dans l'air est $v = 343$ m/s ([ondes et signaux, 2de](../physique-chimie-seconde/10-ondes-signaux-lumiere.md)).

1. Calculer la période $T$ et la longueur d'onde $\lambda$ des ultrasons émis.
2. Calculer la distance $d$ entre le robot et la caisse.
3. Décision : le robot doit-il ralentir ?

**Solution**

1. **Période et longueur d'onde.**

$$T = \frac{1}{f} = \frac{1}{40\,000} = 25\ \mu\text{s} \qquad \lambda = \frac{v}{f} = \frac{343}{40\,000} = 8{,}6 \times 10^{-3}\ \text{m} = 8{,}6\ \text{mm}$$

2. **Distance robot-caisse.** L'onde fait l'aller-retour en $\Delta t = 5{,}8$ ms, donc :

$$d = \frac{v \times \Delta t}{2} = \frac{343 \times 5{,}8 \times 10^{-3}}{2} = \frac{1{,}989}{2} = 0{,}995 \approx 1{,}0\ \text{m}$$

3. **Décision.** $d = 1{,}0$ m $> 0{,}80$ m : **le robot ne ralentit pas**, il avance à vitesse normale vers la caisse.

::: demonstration
**Données.** $f = 40$ kHz ; $v = 343$ m/s ; $\Delta t = 5{,}8$ ms ; seuil 0,80 m.

**On cherche.** $T$, $\lambda$, $d$, et la décision.

**Raisonnement.** Démonstration directe : $T = 1/f$, $\lambda = v/f$, puis trajet aller-retour $2d = v\Delta t$.
**Étape 1, période et longueur d'onde.** $T = 25$ µs ; $\lambda = 8{,}6$ mm.
**Étape 2, distance.** $d = v\Delta t/2 = 0{,}995$ m ≈ 1,0 m.
**Étape 3, décision.** 1,0 m > 0,80 m : pas de ralentissement.

**Conclusion.** $T = 25$ µs ; $\lambda = 8{,}6$ mm ; $d = 1{,}0$ m ; le robot avance normalement. Unités : s, m, m ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Decibels » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html)
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

f, v, dt = 40000.0, 343.0, 5.8e-3
T = 1 / f
lam = v / f
d = v * dt / 2
print("T = 1/f =", fr(T * 1e6, 0), "µs  (25 µs) ;  lambda = v/f =",
      fr(lam * 1000, 1), "mm  (8,6 mm)")
print("d = v.dt/2 =", fr(d, 3), "m  (1,0 m) > 0,80 m -> pas de ralentissement")
```

**Sur le schéma.**

- **Interprétation.** Les arcs représentent la salve d'ultrasons ; le temps d'aller-retour $\Delta t = 5{,}8$ ms donne $d = v\Delta t/2 = 1{,}0$ m, au-dessus du seuil de ralentissement 0,80 m.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Qu'est-ce qu'une onde transporte ?
2. Quelle relation lie célérité, longueur d'onde et fréquence ?
3. Deux machines font 80 dB chacune. Quel est le niveau total ?
4. La lumière entre dans du verre. Qu'est-ce qui reste identique ?
5. Un écho revient après 10 ms, à 343 m/s. À quelle distance est l'obstacle ?

**Solution**

1. De l'énergie, sans transporter de matière. À revoir : [Une onde périodique se propage sans déplacer de matière](#une-onde-periodique-se-propage-sans-deplacer-de-matiere).
2. $v = \lambda \times f$. À revoir : [Fréquence, période, longueur d'onde, célérité](#frequence-periode-longueur-d-onde-celerite).
3. 83 dB : ce sont les intensités qui s'ajoutent. À revoir : [Exercice 6 — Deux convoyeurs identiques](#exercice-6-deux-convoyeurs-identiques).
4. Sa fréquence. La célérité et la longueur d'onde diminuent. À revoir : [La lumière dans un milieu d'indice n](#la-lumiere-dans-un-milieu-d-indice-n).
5. $343 \times 0{,}010/2 = 1{,}7\,\text{m}$ : on divise par 2 pour l'aller-retour. À revoir : [Exercice 7 — Le capteur à ultrasons du robot à ventouses (exercice pivot : mesure de distance par onde)](#exercice-7-le-capteur-a-ultrasons-du-robot-a-ventouses-exercice-pivot-mesure-de-distance-par-onde).

## L'essentiel

- Toute onde périodique vérifie :
  - $\boldsymbol{v = \lambda \times f = \dfrac{\lambda}{T} \qquad f = \dfrac{1}{T}}$
- Niveau sonore :
  - $\boldsymbol{L = 10\,\log\dfrac{I}{I_0}\ \text{(dB)} \qquad I = I_0\,10^{L/10} \qquad I_0 = 10^{-12}\ \text{W/m}^2}$
- On n'additionne pas des dB : on additionne les intensités (2 sources identiques : +3 dB).
- Lumière dans un milieu d'indice $n$ :
  - $\boldsymbol{v = \dfrac{c}{n} \qquad \lambda = \dfrac{\lambda_0}{n} \qquad f \ \text{inchangée}}$
- Spectre visible : 400 nm (violet) à 800 nm (rouge) ; chaque élément a ses raies.
- Capteur à ultrasons : distance $d = \dfrac{v\,\Delta t}{2}$ (aller-retour).
- Image mentale : l'onde qui avance, ses crêtes espacées de λ, et le capteur qui « chronomètre » l'écho.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Fréquence connaissant T | $f = 1/T$ (T en s) | Exercice 1 |
| Longueur d'onde d'une onde | $\lambda = v/f$ | Exemple, exercice 2 |
| Niveau sonore | $L = 10\log(I/I_0)$ | Exemple, exercice 3 |
| Intensité connaissant L | $I = I_0 10^{L/10}$ | Exercice 3 |
| Niveau de 2 sources identiques | $L + 3$ dB | Exercice 6 |
| Célérité et λ dans un milieu n | $v = c/n$, $\lambda = \lambda_0/n$ | Exercice 4 |
| Fréquence d'une radiation | $f = c/\lambda$ | Exercice 5 |
| Distance d'un écho ultrasonore | $d = v\Delta t/2$ | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : ondes périodiques et lumière.
- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : intensité sonore et niveau d'intensité sonore.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Traveling Wave Relationship » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/wavrel.html) : relation entre célérité, longueur d'onde et fréquence.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Decibels » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) : définition du décibel et addition des niveaux.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Spectral Colors » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/vision/specol.html) : longueurs d'onde du spectre visible.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Hydrogen energies and spectrum » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/hyde.html) : raies de l'hydrogène.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — ondes périodiques, fréquence, longueur d'onde et célérité, première](https://www.youtube.com/results?search_query=onde+p%C3%A9riodique+fr%C3%A9quence+longueur+d%27onde+c%C3%A9l%C3%A9rit%C3%A9+v%3D%CE%BBf)
- [YouTube — niveau sonore en décibels et intensité acoustique](https://www.youtube.com/results?search_query=niveau+sonore+d%C3%A9cibel+intensit%C3%A9+acoustique+10+log)
- [YouTube — spectre de la lumière, raies d'émission et d'absorption](https://www.youtube.com/results?search_query=spectre+lumi%C3%A8re+raies+%C3%A9mission+absorption+spectroscopie)
- [Ondes, signaux, lumière — cours de 2de](../physique-chimie-seconde/10-ondes-signaux-lumiere.md)
