---
id: Timmy-PHY-1RE-ECON-001
titre: Électricité : condensateur et régime transitoire RC
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, condensateur, capacité, circuit RC, constante de temps, régime transitoire, charge, décharge, énergie stockée]
ordre: 9
resume: Un condensateur de capacité C stocke une charge q = C u. Dans un circuit RC série, la tension à ses bornes varie en exponentielle : à la charge, u(t) = E(1 − e^(−t/τ)) avec τ = R C ; à la décharge, u(t) = E e^(−t/τ). À t = τ, u atteint 63,2 % de E. L'énergie stockée vaut W = ½ C u².
---

> **Fil rouge 2 (énergie et signaux) et 5 (logique, mesures et signaux)** · **Vient de** : [électricité, courant continu, loi d'Ohm (2de)](../physique-chimie-seconde/11-electricite-courant-continu.md) · [énergie, travail, puissance (2de)](../physique-chimie-seconde/09-energie-travail-puissance.md) · [ondes et signaux (1re)](07-ondes-signaux-spectres.md) · **Sert à** : chiffrement et sécurité de l'automate M221 (1re)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « L'énergie : conversions et transferts » : intensité et débit de charges, puissance et énergie dans un circuit

> **Au-delà du programme** · le condensateur, sa capacité, le circuit RC et la constante de temps sont au programme de terminale. Ce chapitre prolonge le lien entre courant et débit de charges, vu en première.

**À la fin de ce cours, vous saurez :**

- calculer la charge et l'énergie d'un condensateur (exercices 1 et 4) ;
- calculer une constante de temps (exercice 2) ;
- trouver une tension à un instant donné (exercice 3) ;
- trouver l'instant où une tension est atteinte (exercice 5) ;
- choisir une capacité et régler une temporisation (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un condensateur stocke des charges

Un **condensateur** est constitué de deux armatures séparées par un isolant. Mis sous une tension $u$, il se charge : l'armature reliée à la borne + porte la charge $+q$, l'autre $-q$, avec :

$$q = C \times u$$

où $C$ est la **capacité** du condensateur, en **farads** (F). La charge $q$ est en coulombs (C) et la tension $u$ en volts (V).

![Symbole du condensateur (deux armatures) : q = C u ; exemple C = 100 µF, u = 12 V donne q = 1,2 mC et W = ½ C u² = 7,2 mJ stockés](img/09-condensateur.svg)

::: facile
Un condensateur stocke des charges.
La charge stockée vaut q = C × u.
C se mesure en farads.
u en volts, q en coulombs.
:::

## Le circuit RC : une charge qui met du temps

On branche un condensateur initialement déchargé en série avec une résistance $R$ et un générateur de tension $E$. À la fermeture de l'interrupteur, le condensateur ne se charge pas instantanément : la tension à ses bornes croît **exponentiellement** :

$$u_C(t) = E \left(1 - e^{-t/\tau}\right) \qquad \text{avec} \qquad \tau = R \times C$$

$\tau$ est la **constante de temps** du circuit (en s) : au bout de $t = \tau$, $u_C$ atteint 63,2 % de $E$. Au bout de $5\tau$, le régime permanent est pratiquement atteint ($u_C \approx E$). À la **décharge** (générateur remplacé par un fil), $u_C(t) = E\,e^{-t/\tau}$.

::: facile
La résistance freine le courant.
Le condensateur se charge donc peu à peu.
La constante de temps vaut τ = R × C.
Après 1 τ, la charge est à 63 %.
Après 5 τ, elle est presque finie.
:::

## L'énergie stockée

L'énergie stockée dans le condensateur vaut :

$$W = \frac{1}{2}\,C\,u^2 = \frac{1}{2}\,q\,u$$

::: facile
Un condensateur chargé contient de l'énergie.
Cette énergie vaut W = ½ × C × u².
Si la tension double, l'énergie est multipliée par 4.
:::

> **À retenir** : $q = C u$, $\tau = RC$, $u_C(t) = E(1 - e^{-t/\tau})$ en charge, $u_C(t) = E e^{-t/\tau}$ en décharge, $W = \frac{1}{2}Cu^2$.

# Les formules

## La charge du condensateur

$$q = C \, u$$

**Ce que cela représente.**

- **Données.** La capacité $C$ (F) et la tension $u$ (V) aux bornes.
- **Résultat.** $q$ en coulombs (C).
- **Interprétation.** Pour $C = 100\ \mu\text{F} = 10^{-4}$ F et $u = 12$ V : $q = 10^{-4} \times 12 = 1{,}2 \times 10^{-3}$ C = 1,2 mC.
- **Unités.** F × V = C ✓ (1 F = 1 C/V).

## La constante de temps du circuit RC

$$\tau = R \, C$$

**Ce que cela représente.**

- **Données.** La résistance $R$ (Ω) et la capacité $C$ (F).
- **Résultat.** $\tau$ en secondes (s).
- **Interprétation.** $R = 10$ kΩ, $C = 100$ µF : $\tau = 10^{4} \times 10^{-4} = 1{,}0$ s.
- **Unités.** Ω × F = s ✓.

## La charge : u(t) = E(1 − e^(−t/τ))

$$u_C(t) = E\left(1 - e^{-t/\tau}\right) \qquad i(t) = \frac{E}{R}\,e^{-t/\tau}$$

**Ce que cela représente.**

- **Données.** La f.e.m. $E$ (V), la constante de temps $\tau$ (s).
- **Résultat.** $u_C(t)$ en V ; $i(t)$ en A (le courant décroît de $E/R$ à 0).
- **Interprétation.** Avec $E = 12$ V, $\tau = 1{,}0$ s : à $t = \tau$, $u_C = 12(1 - e^{-1}) = 7{,}58$ V ; $i(0) = 12/10^{4} = 1{,}2$ mA.

::: demonstration La tension aux bornes du condensateur en charge
**Données.** Circuit RC série, condensateur initialement déchargé, générateur de f.e.m. $E$ ; loi des mailles et loi du condensateur.

**On cherche.** $u_C(t)$.

**Raisonnement.** Démonstration directe : loi des mailles $E = R i + u_C$ avec $i = dq/dt = C\,du_C/dt$, puis intégration.
**Étape 1, équation différentielle.** $E = R C\,\dfrac{du_C}{dt} + u_C$, soit $\tau\,\dfrac{du_C}{dt} + u_C = E$.

:::: calcul Résolution de l'équation différentielle
- [4] On sépare : $\dfrac{du_C}{E - u_C} = \dfrac{dt}{\tau}$.
- [3] On intègre de 0 à t avec $u_C(0) = 0$ : $-\ln\dfrac{E - u_C}{E} = \dfrac{t}{\tau}$.
- [2] Donc $\dfrac{E - u_C}{E} = e^{-t/\tau}$.
- [1] D'où $u_C(t) = E\left(1 - e^{-t/\tau}\right)$.
::::

**Étape 2, constante de temps.** À $t = \tau$ : $u_C = E(1 - e^{-1}) = 0{,}632\,E$ (63,2 % de E).

**Conclusion.** $u_C(t) = E(1 - e^{-t/\tau})$ avec $\tau = RC$ ; à $t = 5\tau$, $u_C = E(1 - e^{-5}) = 0{,}993\,E \approx E$.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)
:::

## La décharge : u(t) = E e^(−t/τ)

$$u_C(t) = E\,e^{-t/\tau}$$

**Ce que cela représente.**

- **Données.** Le condensateur chargé sous $E$ est déchargé dans $R$.
- **Résultat.** $u_C$ décroît de $E$ à 0 ; à $t = \tau$, $u_C = E/e = 0{,}368\,E$.
- **Interprétation.** Avec $E = 12$ V, $\tau = 1{,}0$ s : à $t = 2\tau$, $u_C = 12\,e^{-2} = 1{,}62$ V.

## L'énergie stockée

$$W = \frac{1}{2}\,C\,u^2 = \frac{1}{2}\,q\,u$$

**Ce que cela représente.**

- **Données.** La capacité $C$ et la tension $u$ aux bornes.
- **Résultat.** $W$ en joules (J).
- **Interprétation.** $C = 100$ µF, $u = 12$ V : $W = \frac{1}{2} \times 10^{-4} \times 144 = 7{,}2 \times 10^{-3}$ J = 7,2 mJ.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $C$ | capacité (F) | 100 µF = 10⁻⁴ F |
| $q$ | charge stockée (C) | 1,2 mC sous 12 V |
| $u_C$ | tension aux bornes (V) | 7,58 V à t = τ |
| $\tau$ | constante de temps RC (s) | 1,0 s ; 2,2 s pour le capteur |
| $W$ | énergie stockée (J) | 7,2 mJ |
| $i$ | courant (A) | 1,2 mA au début de la charge |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ici, l'**ampère (A)** est centrale. Unités dérivées utiles ici : le **coulomb** $1\,\text{C} = 1\,\text{A·s}$, le **farad** $1\,\text{F} = 1\,\text{C/V}$, l'**ohm** $1\,\Omega = 1\,\text{V/A}$ et le **volt** $1\,\text{V} = 1\,\text{W/A}$.

**Exemple — temporisation du capteur de présence devant l'automate M221 (circuit RC).** $R = 10\,\text{kΩ}$ et $C = 100\,\text{µF}$. Conversions **avant** le calcul : $10\,\text{kΩ} = 1{,}0 \times 10^{4}\,\Omega$ ; $100\,\text{µF} = 100 \times 10^{-6} = 1{,}0 \times 10^{-4}\,\text{F}$. Calcul : $\tau = R\,C = 1{,}0 \times 10^{4} \times 1{,}0 \times 10^{-4} = 1{,}0\,\text{s}$. **Vérification** : $\Omega \times \text{F} = (\text{V/A}) \times (\text{A·s/V}) = \text{s}$ ✓. Avec $E = 12\,\text{V}$, à $t = \tau$ : $u_C = 12(1 - e^{-1}) = 7{,}58\,\text{V}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $q = C\,u$ | $C$ en F, $u$ en V | $\text{F} \times \text{V} = \text{C}$ ✓ |
| $\tau = R\,C$ | $R$ en Ω, $C$ en F | $\Omega \times \text{F} = \text{s}$ ✓ |
| $u_C(t) = E(1 - e^{-t/\tau})$ ; $i(t) = (E/R)\,e^{-t/\tau}$ | $E$, $u_C$ en V, $i$ en A, $t$, $\tau$ en s, $R$ en Ω | exposant sans unité ; $\text{V}/\Omega = \text{A}$ ✓ |
| $W = \frac{1}{2}C u^2 = \frac{1}{2}q u$ | $C$ en F, $u$ en V, $q$ en C | $\text{F·V}^2 = \text{C·V} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $\tau = R\,C$ exige $R$ en ohms et $C$ en farads pour un résultat en secondes. Une donnée arrivée en kΩ ou en µF se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : loi d'Ohm<br/>u = R i"] --> B["1re : condensateur<br/>q = C u, τ = RC"]
    C["1re ch6 : énergie<br/>W = 1/2 C u2"] --> B
    B --> D["Charge exponentielle<br/>u = E(1 - e^-t/τ)"]
    B --> E["Temporisation du capteur<br/>de la cellule GMP"]
    E --> F["ch10 : sécurité de<br/>l'automate M221"]
```

En seconde, vous avez manipulé des circuits en courant continu avec la loi d'Ohm $u = Ri$ ([cours de 2de](../physique-chimie-seconde/11-electricite-courant-continu.md)). Le condensateur ajoute le **temps** : la charge met du temps à s'accumuler. La tension varie donc en exponentielle, comme la concentration d'une réaction d'ordre 1 ([chapitre 04](04-cinetique-chimique.md)) avec $\tau$ à la place de $1/k$.

Ce cours sert au chapitre 10 : l'automate M221 de la cellule est protégé électriquement et numériquement.

# Exemple travaillé

**On charge un condensateur de C = 100 µF à travers R = 10 kΩ sous E = 12 V.** Calculer la charge stockée, la constante de temps, la tension à t = τ et l'énergie stockée.

**Étape 1, la constante de temps.**

$$\tau = R \times C = 10 \times 10^{3} \times 100 \times 10^{-6} = 1{,}0\ \text{s}$$

**Étape 2, la tension à t = τ.**

$$u_C(\tau) = E(1 - e^{-1}) = 12 \times 0{,}632 = 7{,}58\ \text{V}$$

**Étape 3, la charge stockée (régime permanent, u = E).**

$$q = C \times E = 100 \times 10^{-6} \times 12 = 1{,}2 \times 10^{-3}\ \text{C} = 1{,}2\ \text{mC}$$

**Étape 4, l'énergie stockée.**

$$W = \frac{1}{2}C E^2 = \frac{1}{2} \times 10^{-4} \times 144 = 7{,}2 \times 10^{-3}\ \text{J} = 7{,}2\ \text{mJ}$$

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

R, C, E = 1.0e4, 100e-6, 12.0
tau = R * C
u_tau = E * (1 - math.exp(-1))
q = C * E
W = 0.5 * C * E * E
print("tau = R.C =", fr(tau, 1), "s")
print("u(tau) = 12(1-e^-1) =", fr(u_tau, 2), "V  (63,2 % de E)")
print("q = C.E =", fr(q * 1000, 2), "mC ;  W = 1/2 C E2 =", fr(W * 1000, 1),
      "mJ")
print("u(5 tau) =", fr(E * (1 - math.exp(-5)), 1), "V  (≈ 12 V)")
```

![Courbe de charge exacte u(t) = 12(1 − e^(−t/1,0)) : à t = τ = 1,0 s, u = 7,58 V (63,2 % de E = 12 V) ; à 5τ, u ≈ 11,9 V](img/09-courbe-charge.svg)

**Sur le graphe.**

- **Courbe.** $u_C(t) = E(1 - e^{-t/\tau})$ part de 0 et tend vers $E = 12$ V (asymptote en pointillés).
- **Lecture.** À $t = \tau = 1{,}0$ s, on lit $u = 7{,}58$ V ✓ (étape 2) ; la tangente à l'origine couperait l'asymptote en $t = \tau$.
- **Interprétation.** Au bout de $5\tau = 5$ s, $u = 11{,}9$ V : le condensateur est pratiquement chargé.

# Pièges classiques

> **Piège classique** : confondre charge et décharge. À la **charge**, $u_C$ part de 0 et monte vers $E$ : $u = E(1 - e^{-t/\tau})$. À la **décharge**, $u_C$ part de $E$ et descend vers 0 : $u = E e^{-t/\tau}$. Inverser les deux formules inverse la courbe. **Détection** : regarder la condition initiale ($u(0) = 0$ en charge, $u(0) = E$ en décharge).

> **Piège n°2** : calculer $\tau = RC$ avec des unités usuelles non converties. $R = 10$ kΩ et $C = 100$ µF donnent $10 \times 100 = 1000$, qui sont des **millisecondes**, pas des secondes ; il faut $R = 10^4\ \Omega$ et $C = 10^{-4}$ F, d'où $\tau = 1{,}0$ s. **Détection** : convertir kΩ en Ω et µF en F avant le calcul (Ω × F = s).

> **Piège n°3** : croire que le condensateur est « plein » à t = τ. À $t = \tau$, il n'est chargé qu'à 63,2 % ; il faut environ $5\tau$ pour dépasser 99 %. **Détection** : $1 - e^{-5} = 0{,}993$ ; lire la courbe à $t = 5\tau$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Charge stockée

**Difficulté : 1/5**

Un condensateur de $C = 100\ \mu\text{F}$ est soumis à $u = 12$ V. Quelle charge $q$ stocke-t-il ?

**Solution**

$$q = C \, u = 100 \times 10^{-6} \times 12 = 1{,}2 \times 10^{-3}\ \text{C} = 1{,}2\ \text{mC}$$

::: demonstration
**Données.** $C = 10^{-4}$ F ; $u = 12$ V.

**On cherche.** $q$.

**Raisonnement.** Démonstration directe : $q = Cu$.

**Conclusion.** $q = 1{,}2 \times 10^{-3}$ C = 1,2 mC. Unités : F × V = C ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C, u = 100e-6, 12.0
print("q = C.u =", format(C * u, ".1e"), "C =", fr(C * u * 1000, 2),
      "mC  (1,2 mC)")
```

## Exercice 2 — Constante de temps

**Difficulté : 2/5**

Un circuit RC associe $R = 10$ kΩ et $C = 100\ \mu\text{F}$. Calculer $\tau$.

**Solution**

$$\tau = R C = 10 \times 10^{3} \times 100 \times 10^{-6} = 1{,}0\ \text{s}$$

::: demonstration
**Données.** $R = 10^{4}\ \Omega$ ; $C = 10^{-4}$ F.

**On cherche.** $\tau$.

**Raisonnement.** Démonstration directe : $\tau = RC$.

**Conclusion.** $\tau = 1{,}0$ s. Unités : Ω × F = s ✓.
:::

```python run
R, C = 10e3, 100e-6
print("tau = R.C =", R * C, "s  (1,0 s)")
```

## Exercice 3 — Tension à t = τ et à t = 5τ

**Difficulté : 3/5**

Circuit RC avec $E = 12$ V et $\tau = 1{,}0$ s. Calculer $u_C$ à $t = \tau$ puis à $t = 5\tau$. Quelle fraction de $E$ cela représente-t-il ?

**Solution**

$$u_C(\tau) = 12(1 - e^{-1}) = 12 \times 0{,}632 = 7{,}58\ \text{V} \quad (63{,}2\ \%)$$

$$u_C(5\tau) = 12(1 - e^{-5}) = 12 \times 0{,}993 = 11{,}9\ \text{V} \quad (99{,}3\ \%)$$

::: demonstration
**Données.** $E = 12$ V ; $\tau = 1{,}0$ s.

**On cherche.** $u_C(\tau)$, $u_C(5\tau)$.

**Raisonnement.** Démonstration directe : $u_C = E(1 - e^{-t/\tau})$.

**Conclusion.** $u_C(\tau) = 7{,}58$ V (63,2 %) ; $u_C(5\tau) = 11{,}9$ V (99,3 %).
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E, tau = 12.0, 1.0
for t in (1.0, 5.0):
    u = E * (1 - math.exp(-t / tau))
    print("t =", t, "s -> u =", fr(u, 2), "V =", fr(u / E * 100, 1), "% de E")
```

## Exercice 4 — Énergie stockée et décharge

**Difficulté : 3/5**

Le condensateur de l'exemple ($C = 100\ \mu\text{F}$, chargé sous $E = 12$ V) est déchargé dans $R = 10$ kΩ.

1. Quelle énergie $W$ a-t-il stockée ?
2. Quelle est la tension à $t = 2\tau$ de la décharge ?
3. Quel était le courant initial $i(0)$ à la charge ?

**Solution**

1. $W = \frac{1}{2}CE^2 = \frac{1}{2} \times 10^{-4} \times 144 = 7{,}2 \times 10^{-3}$ J = 7,2 mJ.
2. En décharge : $u_C(2\tau) = E e^{-2} = 12 \times 0{,}1353 = 1{,}62$ V.
3. $i(0) = E/R = 12/10^{4} = 1{,}2 \times 10^{-3}$ A = 1,2 mA.

::: demonstration
**Données.** $C = 10^{-4}$ F ; $E = 12$ V ; $R = 10^{4}\ \Omega$ ; $\tau = 1{,}0$ s.

**On cherche.** $W$, $u_C(2\tau)$, $i(0)$.

**Raisonnement.** Démonstration directe : $W = \frac{1}{2}CE^2$ ; décharge $u = E e^{-t/\tau}$ ; courant initial $i(0) = E/R$.

**Conclusion.** $W = 7{,}2$ mJ ; $u(2\tau) = 1{,}62$ V ; $i(0) = 1{,}2$ mA.
:::

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C, E, R = 100e-6, 12.0, 1.0e4
tau = R * C
W = 0.5 * C * E * E
u2 = E * math.exp(-2)
i0 = E / R
print("W = 1/2 C E2 =", fr(W * 1000, 1), "mJ")
print("u(2 tau) = E e^-2 =", fr(u2, 2), "V ;  i(0) = E/R =", fr(i0 * 1000, 1),
      "mA")
```

## Exercice 5 — Instant où u atteint une valeur donnée

**Difficulté : 4/5**

En charge sous $E = 12$ V avec $\tau = 1{,}0$ s, à quel instant $t$ la tension atteint-elle $u = 3{,}3$ V ?

**Solution**

De $u = E(1 - e^{-t/\tau})$, on isole : $e^{-t/\tau} = 1 - u/E$, donc $t = -\tau \ln(1 - u/E)$ :

$$t = -1{,}0 \times \ln\left(1 - \frac{3{,}3}{12}\right) = -\ln(0{,}725) = 0{,}322\ \text{s} \approx 0{,}32\ \text{s}$$

Vérification : $u(0{,}322) = 12(1 - e^{-0{,}322}) = 12(1 - 0{,}725) = 3{,}3$ V ✓.

::: demonstration
**Données.** $E = 12$ V ; $\tau = 1{,}0$ s ; $u = 3{,}3$ V.

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : inversion de $u = E(1 - e^{-t/\tau})$.

**Conclusion.** $t = -\tau \ln(1 - u/E) = 0{,}32$ s.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E, tau, u = 12.0, 1.0, 3.3
t = -tau * math.log(1 - u / E)
print("t = -tau ln(1 - u/E) =", fr(t, 3), "s  (0,32 s)")
print("verif : u = E(1-e^-t/tau) =", fr(E * (1 - math.exp(-t / tau)), 2), "V")
```

## Exercice 6 — Capacité inconnue

**Difficulté : 4/5**

Un circuit RC a pour constante de temps $\tau = 2{,}2$ s avec $R = 22$ kΩ. Quelle est la capacité $C$ du condensateur ?

**Solution**

$$C = \frac{\tau}{R} = \frac{2{,}2}{22 \times 10^{3}} = 1{,}0 \times 10^{-4}\ \text{F} = 100\ \mu\text{F}$$

::: demonstration
**Données.** $\tau = 2{,}2$ s ; $R = 22\,000\ \Omega$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : de $\tau = RC$, on isole $C = \tau/R$.

**Conclusion.** $C = 1{,}0 \times 10^{-4}$ F = 100 µF. Unités : s/Ω = F ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

tau, R = 2.2, 22e3
C = tau / R
print("C = tau/R =", C, "F =", fr(C * 1e6, 1), "µF  (100 µF)")
```

## Exercice 7 — Temporisation du capteur de présence du convoyeur (exercice pivot : électronique de la cellule)

**Difficulté : 5/5**

Le capteur de présence du convoyeur de la cellule de palettisation envoie son signal à l'automate **M221** à travers un circuit RC de temporisation : $R = 22$ kΩ, $C = 100\ \mu\text{F}$, alimentation $E = 5$ V. L'entrée de l'automate bascule à 1 quand la tension atteint le seuil $u_{seuil} = 3{,}3$ V.

![1. Le convoyeur, la caisse et le capteur. 2. Le circuit RC (R = 22 kΩ, C = 100 µF, E = 5 V) envoie le signal à l'automate M221. 3. Calculs : τ = 2,2 s, seuil 3,3 V atteint à t = 2,4 s](img/09-pivot-capteur.svg)

**Rappel.** En courant continu, la tension aux bornes d'une résistance vaut $u = R\,i$ ([électricité, loi d'Ohm, cours de 2de](../physique-chimie-seconde/11-electricite-courant-continu.md)). C'est elle qui, avec la loi du condensateur $q = Cu$, donne l'équation du circuit RC. L'énergie stockée vaut $W = \frac{1}{2}Cu^2$ ([énergie, cours de 2de](../physique-chimie-seconde/09-energie-travail-puissance.md)).

1. Calculer la constante de temps $\tau$ du circuit.
2. À quel instant $t$ le seuil de 3,3 V est-il atteint ?
3. Quelle énergie le condensateur a-t-il stockée à cet instant ?
4. Décision : la temporisation doit être comprise entre 2,0 s et 3,0 s. Le réglage convient-il ?

**Solution**

1. **Constante de temps.**

$$\tau = R C = 22 \times 10^{3} \times 100 \times 10^{-6} = 2{,}2\ \text{s}$$

2. **Instant du seuil.** De $u = E(1 - e^{-t/\tau})$ :

$$t = -\tau \ln\left(1 - \frac{u_{seuil}}{E}\right) = -2{,}2 \times \ln\left(1 - \frac{3{,}3}{5}\right) = -2{,}2 \times \ln(0{,}34) = 2{,}2 \times 1{,}079 = 2{,}37 \approx 2{,}4\ \text{s}$$

3. **Énergie stockée à cet instant.**

$$W = \frac{1}{2}C u_{seuil}^2 = \frac{1}{2} \times 10^{-4} \times 3{,}3^2 = 5{,}4 \times 10^{-4}\ \text{J} = 0{,}54\ \text{mJ}$$

4. **Décision.** $2{,}0\ \text{s} \leq 2{,}4\ \text{s} \leq 3{,}0\ \text{s}$ ✓ : **le réglage convient**, le signal « caisse présente » est validé 2,4 s après la détection, ce qui ignore les passages trop courts. (Valeurs simplifiées : les entrées d'un vrai automate travaillent souvent en 24 V, à travers un circuit d'adaptation.)

::: demonstration
**Données.** $R = 22$ kΩ ; $C = 100$ µF ; $E = 5$ V ; $u_{seuil} = 3{,}3$ V ; plage [2,0 ; 3,0] s.

**On cherche.** $\tau$, $t$, $W$, et la décision.

**Raisonnement.** Démonstration directe : $\tau = RC$, puis inversion de $u = E(1-e^{-t/\tau})$, puis $W = \frac{1}{2}Cu^2$, comparaison à la plage.
**Étape 1, constante de temps.** $\tau = 2{,}2$ s.
**Étape 2, instant du seuil.** $t = -\tau\ln(1 - 3{,}3/5) = 2{,}37$ s ≈ 2,4 s.
**Étape 3, énergie.** $W = \frac{1}{2} \times 10^{-4} \times 10{,}89 = 5{,}4 \times 10^{-4}$ J.
**Étape 4, décision.** 2,4 s ∈ [2,0 ; 3,0] s : réglage validé.

**Conclusion.** $\tau = 2{,}2$ s ; $t = 2{,}4$ s ; $W = 0{,}54$ mJ ; temporisation conforme. Unités : s, s, J ✓.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

R, C, E, us = 22e3, 100e-6, 5.0, 3.3
tau = R * C
t = -tau * math.log(1 - us / E)
W = 0.5 * C * us * us
print("tau = R.C =", fr(tau, 1), "s")
print("t seuil = -tau ln(1-us/E) =", fr(t, 2), "s  (2,4 s)")
print("W = 1/2 C us^2 =", fr(W * 1000, 2), "mJ")
print("2,0 <= 2,4 <= 3,0 -> reglage conforme")
```

**Sur le schéma.**

- **Interprétation.** Le dessin du circuit RC et du convoyeur reprend les mêmes valeurs : $R = 22$ kΩ, $C = 100$ µF, $E = 5$ V, seuil 3,3 V atteint à $t = 2{,}4$ s. L'énergie stockée vaut 0,54 mJ à cet instant.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que stocke un condensateur ?
2. Quelle est la constante de temps pour 10 kΩ et 100 µF ?
3. À $t = \tau$, quelle part de la tension finale est atteinte ?
4. Au bout de combien de temps la charge est-elle presque finie ?
5. On double la résistance. Que devient la durée de charge ?

**Solution**

1. Des charges électriques, donc de l'énergie. À revoir : [Un condensateur stocke des charges](#un-condensateur-stocke-des-charges).
2. $10^{4} \times 10^{-4} = 1{,}0\,\text{s}$. À revoir : [La constante de temps du circuit RC](#la-constante-de-temps-du-circuit-rc).
3. 63,2 %. À revoir : [Exercice 3 — Tension à t = τ et à t = 5τ](#exercice-3-tension-a-t-et-a-t-5).
4. Environ $5\tau$ : on atteint 99,3 %. À revoir : [Pièges classiques](#pieges-classiques).
5. Elle double, car $\tau = RC$. À revoir : [La constante de temps du circuit RC](#la-constante-de-temps-du-circuit-rc).

## L'essentiel

- Condensateur :
  - $\boldsymbol{q = C\,u}$ \ (C en F, u en V, q en C)
- Circuit RC, constante de temps :
  - $\boldsymbol{\tau = R\,C}$ \ (en s)
- Charge : $u_C$ monte de 0 vers $E$ ; décharge : $u_C$ descend de $E$ vers 0 :
  - $\boldsymbol{u_C(t) = E\left(1 - e^{-t/\tau}\right) \text{ (charge)} \qquad u_C(t) = E\,e^{-t/\tau} \text{ (décharge)}}$
- À $t = \tau$ : 63,2 % de $E$ en charge, 36,8 % en décharge ; à $5\tau$ : régime permanent.
- Énergie stockée :
  - $\boldsymbol{W = \dfrac{1}{2}C\,u^2 = \dfrac{1}{2}q\,u}$
- Image mentale : la courbe exponentielle qui monte (charge) ou descend (décharge), coupée à 63 % à t = τ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Charge stockée | $q = C u$ | Exercice 1 |
| Constante de temps | $\tau = RC$ (Ω × F = s) | Exercice 2 |
| Tension en charge | $u = E(1 - e^{-t/\tau})$ | Exemple, ex. 3 |
| Tension en décharge | $u = E e^{-t/\tau}$ | Exercice 4 |
| Instant d'un seuil u | $t = -\tau \ln(1 - u/E)$ | Exercices 5 et 7 |
| Énergie stockée | $W = \frac{1}{2}Cu^2$ | Exercice 4 et 7 |
| Capacité inconnue | $C = \tau/R$ | Exercice 6 |
| Courant initial | $i(0) = E/R$ | Exercice 4 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : condensateur, circuit RC et constante de temps.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : intensité et débit de charges.
- [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf) : équation du circuit RC, charge et décharge.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Capacitance » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/capac.html) : capacité et charge d'un condensateur.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Energy Stored on a Capacitor » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/capeng.html) : énergie stockée.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — condensateur, capacité et circuit RC, constante de temps, première](https://www.youtube.com/results?search_query=condensateur+capacit%C3%A9+circuit+RC+constante+de+temps+charge+premi%C3%A8re)
- [YouTube — charge et décharge exponentielle d'un condensateur](https://www.youtube.com/results?search_query=charge+d%C3%A9charge+condensateur+exponentielle+u%3DE(1-e^-t%2FRC))
- [Électricité, courant continu, loi d'Ohm — cours de 2de](../physique-chimie-seconde/11-electricite-courant-continu.md)
