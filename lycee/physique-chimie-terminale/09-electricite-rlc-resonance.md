---
id: Timmy-PHY-TLE-ERLC-001
titre: Régimes transitoires RLC et résonance en électricité
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, électricité, circuit RLC, régime transitoire, résonance, facteur de qualité, bande passante, alimentation à découpage]
ordre: 9
resume: En régime transitoire, un circuit RC se charge avec la constante de temps τ = R·C : u_C(t) = E(1 − e^(−t/τ)). Un circuit RLC libre oscille (régime pseudo-périodique) à la pseudo-période T ≈ 2π·√(L·C). En régime sinusoïdal forcé, l'intensité est maximale à la résonance f₀ = 1/(2π·√(L·C)), avec le facteur de qualité Q = (1/R)·√(L/C) et la bande passante Δf = f₀/Q. C'est le réglage du filtre de l'alimentation 24 V du convoyeur 48 W de la cellule de palettisation.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Fil rouge 5 (énergie : conversions et transferts)** · **Vient de** : [condensateur RC (1re)](../physique-chimie-premiere/09-electricite-condensateur-rc.md) · [oscillateurs mécaniques (chap. 5)](05-mouvement-newton-oscillateurs.md) · [titrages et cinétique (chap. 4)](04-titrages-suivi-cinetique.md) · **Sert à** : [premier et second principes, bilans (chap. 10)](10-thermodynamique-bilans.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Ondes et signaux » : dynamique d'un système électrique, comportement capacitif, circuit RC série, charge et décharge d'un condensateur, temps caractéristique

> **Au-delà du programme** · le programme s'arrête au circuit RC. La bobine, le circuit RLC, la résonance et le facteur de qualité s'étudient après le bac (et en STI2D pour une part). Ils sont présentés ici pour comprendre un filtre d'alimentation.

**À la fin de ce cours, vous saurez :**

- calculer un temps caractéristique et une tension de charge (exercice 1) ;
- calculer l'énergie d'un condensateur (exercice 2) ;
- étudier l'établissement du courant dans une bobine (exercice 3) ;
- calculer une fréquence de résonance et un facteur de qualité (exercices 4 à 6) ;
- choisir le condensateur d'un filtre (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le régime transitoire : le condensateur se charge

Quand on ferme un circuit RC série (résistance $R$, condensateur $C$, alimentation de f.é.m. $E$), la tension $u_C$ aux bornes du condensateur monte progressivement vers $E$ avec la **constante de temps** $\tau = R C$ :

$$u_C(t) = E\left(1 - e^{-t/\tau}\right)$$

À $t = \tau$, $u_C = 0{,}63\,E$ ; à $t = 5\tau$, $u_C \approx 0{,}99\,E$ : le régime permanent est atteint. L'énergie stockée vaut $E_C = \frac{1}{2} C u_C^2$. Dans la cellule de palettisation, l'alimentation 24 V de l'automate M221 comporte des condensateurs de filtrage qui se chargent à la mise sous tension.

![1. Circuit RC : u_C(t) = E(1 − e^(−t/τ)) avec τ = RC ; à t = τ, u_C = 63 % de E. 2. Circuit RLC série en régime sinusoïdal : à la résonance f₀ = 1/(2π√(LC)), l'intensité I est maximale (courbe en pointe), de largeur Δf = f₀/Q](img/09-rlc-transitoire-resonance.svg)

::: facile
Un condensateur se charge en un temps τ = R·C.
Après 5τ, il est presque plein.
Un circuit résistance-bobine-condensateur (RLC) oscille comme un ressort.
À la résonance, le courant est maximal.
La fréquence de résonance vaut f₀ = 1/(2π√(LC)).
:::

## La résonance électrique

En régime sinusoïdal forcé, un circuit RLC série alimenté sous la tension $U$ présente une intensité $I$ qui passe par un **maximum** à la fréquence de résonance $f_0 = \dfrac{1}{2\pi\sqrt{LC}}$.

L'acuité de cette résonance se mesure par le **facteur de qualité** $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}$ : plus $Q$ est grand, plus la courbe $I(f)$ est étroite (bande passante $\Delta f = f_0/Q$). À la résonance, le circuit est purement résistif et la puissance vaut $P = U^2/R$.

::: facile
On alimente le circuit avec une tension alternative.
On fait varier sa fréquence.
À une certaine fréquence, le courant devient maximal.
C'est la résonance.
La résistance limite alors le courant.
:::

> **À retenir** : transitoire RC : $u_C = E(1 - e^{-t/\tau})$ avec $\tau = RC$ ; RLC libre : pseudo-période $T \approx 2\pi\sqrt{LC}$ ; résonance : $f_0 = \dfrac{1}{2\pi\sqrt{LC}}$, $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}$, $\Delta f = f_0/Q$, $I_{max} = U/R$, $P = U^2/R$ à la résonance.

# Les formules

## Régime transitoire RC : τ = RC et u_C(t) = E(1 − e^(−t/τ))

$$\tau = R\,C \qquad u_C(t) = E\left(1 - e^{-t/\tau}\right) \qquad i(t) = \frac{E}{R}\,e^{-t/\tau}$$

**Ce que cela représente.**

- **Données.** La résistance $R$ (Ω), la capacité $C$ (F), la tension $E$ (V) de l'alimentation.
- **Résultat.** La constante de temps $\tau$ (s) ; à $t = \tau$, $u_C = 0{,}63E$ et $i = 0{,}37 E/R$.
- **Interprétation.** L'énergie stockée dans le condensateur vaut $E_C = \frac{1}{2} C u_C^2$ (J) ; en régime permanent, $u_C = E$ et $i = 0$.
- **Unités.** Ω × F = (V/A) × (C/V) = C/A = s ✓.

::: demonstration La constante de temps τ = RC
**Données.** Circuit RC série, résistance $R$, condensateur $C$ initialement déchargé, alimentation $E$.

**On cherche.** L'équation de $u_C(t)$ et la constante de temps.

**Raisonnement.** Démonstration directe : loi des mailles $E = u_R + u_C = R i + u_C$, avec $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$.
**Étape 1, équation différentielle.** $E = R C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C$.

:::: calcul De la loi des mailles à u_C(t)
- [4] $RC\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = E$, avec $u_C(0) = 0$.
- [3] Solution de l'équation linéaire du premier ordre : $u_C(t) = E + A e^{-t/(RC)}$.
- [2] Condition initiale : $0 = E + A$, donc $A = -E$.
- [1] $u_C(t) = E\left(1 - e^{-t/\tau}\right)$ avec $\tau = RC$.
::::

**Conclusion.** $\tau = RC$ (unité : s ✓) ; à $t = \tau$, $u_C = E(1 - e^{-1}) = 0{,}63E$.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)
:::

## Oscillateur RLC libre : T ≈ 2π·√(L·C)

Pour un circuit RLC série ($r$ résistance totale, $L$, $C$) initialement chargé, la loi des mailles donne l'équation de l'oscillateur :

$$L\frac{\mathrm{d}^2 q}{\mathrm{d}t^2} + r\frac{\mathrm{d}q}{\mathrm{d}t} + \frac{q}{C} = 0 \qquad \text{soit} \qquad \frac{\mathrm{d}^2 u_C}{\mathrm{d}t^2} + \frac{r}{L}\frac{\mathrm{d}u_C}{\mathrm{d}t} + \frac{1}{LC}u_C = 0$$

**Ce que cela représente.**

- **Données.** L'inductance $L$ (H), la capacité $C$ (F), la résistance totale $r$ (Ω).
- **Résultat.** Si l'amortissement est faible ($r$ petit), régime **pseudo-périodique** de pseudo-période $T \approx T_0 = 2\pi\sqrt{LC}$ (même forme que l'oscillateur mécanique du [chapitre 5](05-mouvement-newton-oscillateurs.md), avec $\omega_0 = 1/\sqrt{LC}$). Régimes critique et apériodique si $r$ est grand.
- **Interprétation.** L'énergie oscille entre le condensateur ($E_C = \frac{1}{2}Cu_C^2$) et la bobine ($E_L = \frac{1}{2}Li^2$) et se dissipe dans $r$.
- **Unités.** √(H·F) = √((V·s/A)(C/V)) = √(s·C/A) = s ✓.

## Résonance en régime sinusoïdal forcé : f₀, Q, Δf

Circuit RLC série alimenté sous tension sinusoïdale $U$ de fréquence $f$ :

$$f_0 = \frac{1}{2\pi\sqrt{LC}} \qquad Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{L\omega_0}{R} \qquad \Delta f = \frac{f_0}{Q} \qquad I_{max} = \frac{U}{R} \quad \text{à } f = f_0$$

**Ce que cela représente.**

- **Données.** $R$, $L$, $C$ du circuit ; $U$ efficace de l'alimentation.
- **Résultat.** La fréquence de résonance $f_0$ (Hz), le facteur de qualité $Q$ (sans unité), la bande passante $\Delta f$ (Hz) à −3 dB, l'intensité maximale $I_{max}$ à la résonance.
- **Interprétation.** À la résonance, $u_L$ et $u_C$ se compensent : le circuit se comporte comme $R$ seul, le déphasage courant-tension est nul ($\cos\varphi = 1$) et la puissance vaut $P = U I = U^2/R$.
- **Unités.** 1/√(H·F) = s⁻¹ = Hz ✓ ; Q et cosφ sans unité ✓.

## Puissance en régime sinusoïdal : P = U·I·cosφ

$$P = U\,I\cos\varphi \qquad \text{avec} \qquad \tan\varphi = \frac{L\omega - \dfrac{1}{C\omega}}{R}$$

**Ce que cela représente.**

- **Données.** Les valeurs efficaces $U$ (V) et $I$ (A), le déphasage $\varphi$ entre $u$ et $i$.
- **Résultat.** La puissance active $P$ en watts (W).
- **Interprétation.** À la résonance, $\varphi = 0$ et $P = UI = U^2/R$ (maximum). Hors résonance, $P$ diminue.
- **Unités.** V × A = W ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\tau = RC$ | constante de temps (s) | alimentation 24 V : R = 100 Ω, C = 1 000 µF → τ = 0,10 s |
| $E_C = \frac{1}{2}Cu_C^2$ | énergie du condensateur (J) | C = 1 000 µF à 24 V : 0,29 J |
| $E_L = \frac{1}{2}Li^2$ | énergie de la bobine (J) | L = 100 mH à 2 A : 0,20 J |
| $f_0 = 1/(2\pi\sqrt{LC})$ | fréquence de résonance (Hz) | filtre du convoyeur : f₀ = 159 Hz |
| $Q$ | facteur de qualité (sans unité) | Q = 10 |
| $\Delta f = f_0/Q$ | bande passante (Hz) | Δf = 15,9 Hz |
| $I_{max} = U/R$ | intensité à la résonance (A) | U = 24 V, R = 10 Ω : 2,4 A |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont l'ohm ($1\ \Omega = 1\ \text{V/A} = 1\ \text{kg·m}^2\text{·s}^{-3}\text{·A}^{-2}$), le farad ($1\ \text{F} = 1\ \text{C/V} = 1\ \text{s}^4\text{·A}^2\text{·m}^{-2}\text{·kg}^{-1}$), le henry ($1\ \text{H} = 1\ \text{V·s/A} = 1\ \text{kg·m}^2\text{·s}^{-2}\text{·A}^{-2}$), le hertz et le watt ($1\ \text{W} = 1\ \text{J/s}$). Les préfixes usuels ne sont pas SI : $1\ \text{mH} = 10^{-3}\ \text{H}$, $1\ \text{µF} = 10^{-6}\ \text{F}$, $1\ \text{kHz} = 10^{3}\ \text{Hz}$.

**Exemple — le convoyeur 48 W de la cellule de palettisation.** Le convoyeur (moteur 48 W, robot à ventouses, automate M221) est alimenté en 24 V continu. Courant absorbé : $I = P/U = 48/24 = 2{,}0\ \text{A}$. Résistance apparente du moteur : $R = U/I = 24/2{,}0 = 12\ \Omega$.

Le condensateur de filtrage de l'alimentation a $C = 1\,000\ \text{µF}$ : on convertit **avant** de calculer, $C = 1\,000 \times 10^{-6}\ \text{F} = 10^{-3}\ \text{F}$. Avec $R_{filtre} = 100\ \Omega$, la constante de temps vaut $\tau = R C = 100 \times 10^{-3} = 0{,}10\ \text{s}$. Énergie stockée à 24 V : $E_C = \frac{1}{2} C U^2 = \frac{1}{2} \times 10^{-3} \times 24^2 = 0{,}288\ \text{J}$. **Vérification** : à $t = 5\tau = 0{,}50$ s, $u_C = 24 \times (1 - e^{-5}) = 24 \times 0{,}993 = 23{,}8$ V ≈ 24 V ✓ (régime permanent atteint).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\tau = RC$ | $R$ en Ω, $C$ en F | Ω·F = s ✓ |
| $u_C = E(1 - e^{-t/\tau})$ | $t$, $\tau$ en s, $E$ en V | t/τ sans unité ; V ✓ |
| $E_C = \frac{1}{2}Cu^2$ ; $E_L = \frac{1}{2}Li^2$ | $C$ en F, $u$ en V ; $L$ en H, $i$ en A | F·V² = J ; H·A² = J ✓ |
| $f_0 = 1/(2\pi\sqrt{LC})$ | $L$ en H, $C$ en F | 1/√(H·F) = Hz ✓ |
| $Q = \frac{1}{R}\sqrt{L/C}$ | $R$ en Ω, $L$ en H, $C$ en F | Ω⁻¹·√(H/F) = sans unité ✓ |
| $P = U I \cos\varphi$ | $U$ en V, $I$ en A | V·A = W ✓ |
| $I_{max} = U/R$ | $U$ en V, $R$ en Ω | V/Ω = A ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $\tau = RC$, $C$ doit être en farads (1 000 µF = 10⁻³ F, convertir **avant**). Dans $f_0$, $L$ en henry et $C$ en farad (10 mH = 10⁻² H, 100 µF = 10⁻⁴ F). L'exposant $-t/\tau$ doit être sans unité.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Condensateur RC<br/>(1re)"] --> B["Transitoire :<br/>τ = RC"]
    C["Oscillateur mécanique<br/>(chap. 5)"] --> D["RLC libre :<br/>T ≈ 2π√(LC)"]
    B --> E["Résonance RLC<br/>f₀ = 1/(2π√(LC))"]
    D --> E
    E --> F["Filtre de l'alimentation<br/>24 V du convoyeur"]
    E --> G["Bilans d'énergie<br/>(chap. 10)"]
```

En première, le [circuit RC](../physique-chimie-premiere/09-electricite-condensateur-rc.md) a donné la charge du condensateur ; le [chapitre 5](05-mouvement-newton-oscillateurs.md) a donné l'oscillateur mécanique $T_0 = 2\pi\sqrt{m/k}$. Ce chapitre montre l'analogie exacte : en remplaçant $m$ par $L$ et $k$ par $1/C$, on retrouve $T_0 = 2\pi\sqrt{LC}$ — l'électricité « imite » la mécanique.

Ce cours sert au [chapitre 10](10-thermodynamique-bilans.md) : la puissance électrique $P = UI\cos\varphi$ du convoyeur (48 W) entre dans les bilans d'énergie de la cellule de palettisation.

# Exemple travaillé

**Régler le filtre RLC de l'alimentation à découpage du convoyeur.** Le convoyeur de la cellule de palettisation (moteur 48 W sous 24 V) est alimenté par une alimentation à découpage. Son filtre de sortie est un circuit RLC série : $R = 10\ \Omega$, $L = 100\ \text{mH}$, $C = 10\ \text{µF}$.

Le convoyeur se branche aux bornes du condensateur. On étudie ici le filtre seul, convoyeur débranché. Calculer la fréquence de résonance $f_0$, le facteur de qualité $Q$, la bande passante $\Delta f$, et l'intensité maximale si la composante alternative vaut $U = 24\ \text{V}$ à la résonance. Quelle puissance est alors dissipée ?

![1. Schéma du filtre RLC série (R = 10 Ω, L = 100 mH, C = 10 µF) entre l'alimentation à découpage et le convoyeur 48 W de la cellule de palettisation. 2. Courbe de résonance I(f) : pic à f₀ = 159 Hz, I_max = U/R = 2,4 A, bande passante Δf = f₀/Q = 15,9 Hz à −3 dB ; P = U²/R = 57,6 W à la résonance](img/09-exemple-filtre.svg)

**Étape 1, convertir les unités.** $L = 100\ \text{mH} = 0{,}100\ \text{H}$ ; $C = 10\ \text{µF} = 1{,}0 \times 10^{-5}\ \text{F}$.

**Étape 2, la fréquence de résonance.**

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = \frac{1}{2\pi\sqrt{0{,}100 \times 1{,}0 \times 10^{-5}}} = \frac{1}{2\pi\sqrt{10^{-6}}} = \frac{1}{2\pi \times 10^{-3}} = 159\ \text{Hz}$$

**Étape 3, le facteur de qualité et la bande passante.**

$$Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{10}\sqrt{\frac{0{,}100}{1{,}0 \times 10^{-5}}} = \frac{1}{10}\sqrt{10^{4}} = \frac{100}{10} = 10$$

$$\Delta f = \frac{f_0}{Q} = \frac{159}{10} = 15{,}9\ \text{Hz}$$

**Étape 4, intensité et puissance à la résonance.**

$$I_{max} = \frac{U}{R} = \frac{24}{10} = 2{,}4\ \text{A} \qquad P = \frac{U^2}{R} = \frac{24^2}{10} = 57{,}6\ \text{W}$$

**Étape 5, vérifier.** À la résonance, $L\omega_0 = 1/(C\omega_0)$ : $0{,}100 \times 2\pi \times 159 = 100\ \Omega$ et $1/(10^{-5} \times 2\pi \times 159) = 100\ \Omega$ ✓ (les réactances se compensent).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

R, L, C, U = 10.0, 100e-3, 10e-6, 24.0
f0 = 1 / (2 * math.pi * math.sqrt(L * C))
Q = (1 / R) * math.sqrt(L / C)
print("f0 =", fr(f0, 1), "Hz ;  Q =", fr(Q, 1), ";  Delta f =", fr(f0 / Q, 1),
      "Hz")
print("I_max = U/R =", fr(U / R, 1), "A ;  P = U^2/R =", fr(U ** 2 / R, 1),
      "W")
print("verif : L.w0 =", fr(L * 2 * math.pi * f0, 0), "ohm ;  1/(C.w0) =",
      fr(1 / (C * 2 * math.pi * f0), 0), "ohm")
```

**Sur le schéma.**

- **Interprétation.** La courbe $I(f)$ (panneau 2) culmine à $f_0 = 159$ Hz avec $I_{max} = 2{,}4$ A ; la largeur de la courbe, mesurée à $I_{max}/\sqrt{2}$ (soit −3 dB), vaut 15,9 Hz, centrée sur $f_0$ ✓.

# Pièges classiques

> **Piège classique** : oublier de convertir µF, mH, kHz en unités SI avant le calcul. Avec $C = 10$ (au lieu de 10⁻⁵ F), on trouverait $f_0 = 1/(2\pi\sqrt{0{,}1 \times 10}) = 0{,}16$ Hz, absurde. **Détection** : écrire $10\ \text{µF} = 10^{-5}\ \text{F}$, $100\ \text{mH} = 0{,}1\ \text{H}$ avant toute formule.

> **Piège n°2** : confondre fréquence propre $f_0 = 1/(2\pi\sqrt{LC})$ et pseudo-période du régime libre. En régime libre peu amorti, la pseudo-période vaut $T \approx 2\pi\sqrt{LC}$ (la même valeur que $1/f_0$), mais avec amortissement fort (régime apériodique), il n'y a plus d'oscillation. **Détection** : préciser le régime (pseudo-périodique si $Q > 1/2$).

> **Piège n°3** : croire qu'à la résonance le courant est infini. Il vaut $I_{max} = U/R$, limité par la résistance. Sans résistance (R = 0, idéal), l'amplitude diverge : un pont ou une machine peuvent être détruits de cette façon. **Détection** : toujours écrire $I_{max} = U/R$ avec le vrai $R$ du circuit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Constante de temps RC

**Difficulté : 1/5**

Un circuit RC série a $R = 100\ \Omega$ et $C = 1\,000\ \text{µF}$, alimenté sous $E = 24\ \text{V}$. Calculer $\tau$, puis $u_C$ à $t = \tau$ et à $t = 5\tau$.

**Solution**

$C = 1\,000 \times 10^{-6}\ \text{F} = 10^{-3}\ \text{F}$.

$$\tau = RC = 100 \times 10^{-3} = 0{,}10\ \text{s}$$

$$u_C(\tau) = 24(1 - e^{-1}) = 24 \times 0{,}632 = 15{,}2\ \text{V} \qquad u_C(5\tau) = 24(1 - e^{-5}) = 23{,}8\ \text{V}$$

::: demonstration
**Données.** $R = 100$ Ω ; $C = 10^{-3}$ F ; $E = 24$ V.

**On cherche.** $\tau$, $u_C(\tau)$, $u_C(5\tau)$.

**Raisonnement.** Démonstration directe : $\tau = RC$, puis $u_C = E(1 - e^{-t/\tau})$.

**Conclusion.** $\tau = 0{,}10$ s ; $u_C(\tau) = 15{,}2$ V (63 %) ; $u_C(5\tau) = 23{,}8$ V (99 %). Unités : s, V ✓.
:::

```python run
import math
R, C, E = 100.0, 1000e-6, 24.0
tau = R * C
print("tau = R.C =", format(tau, ".2f").replace(".", ","), "s")
print("u_C(tau) =", format(E * (1 - math.exp(-1)), ".1f").replace(".", ","),
      "V (63 %)")
print("u_C(5tau) =", format(E * (1 - math.exp(-5)), ".1f").replace(".", ","),
      "V (99 %)")
```

## Exercice 2 — Énergie stockée dans un condensateur

**Difficulté : 2/5**

Le condensateur de filtrage de l'alimentation 24 V de l'automate M221 a $C = 1\,000\ \text{µF}$ et est chargé sous $u_C = 24\ \text{V}$. Calculer l'énergie stockée $E_C$. Si on double la tension, par quel facteur est multipliée $E_C$ ?

**Solution**

$$E_C = \frac{1}{2} C u_C^2 = \frac{1}{2} \times 10^{-3} \times 24^2 = 0{,}288\ \text{J}$$

Si $u_C$ double (48 V) : $E_C' = \frac{1}{2} \times 10^{-3} \times 48^2 = 1{,}152\ \text{J} = 4 \times E_C$ ✓ ($E_C$ proportionnelle à $u^2$).

::: demonstration
**Données.** $C = 10^{-3}$ F ; $u_C = 24$ V.

**On cherche.** $E_C$.

**Raisonnement.** Démonstration directe : $E_C = \frac{1}{2}Cu^2$.

**Conclusion.** $E_C = 0{,}288$ J ; doubler la tension quadruple l'énergie. Unité : J ✓.
:::

```python run
C, u = 1000e-6, 24.0
print("E_C = 0,5.C.u^2 =", format(0.5 * C * u ** 2, ".3f").replace(".", ","),
      "J")
print("a 48 V :", format(0.5 * C * 48 ** 2, ".3f").replace(".", ","), "J (x4)")
```

## Exercice 3 — Circuit RL : τ = L/R

**Difficulté : 3/5**

Une bobine de $L = 0{,}50\ \text{H}$ et de résistance $r = 5{,}0\ \Omega$ est alimentée sous $E = 12\ \text{V}$ (circuit RL série). Calculer $\tau$, l'intensité en régime permanent $I_{max}$, et $i$ à $t = \tau$. Rappeler l'expression de $u_L = L\,\mathrm{d}i/\mathrm{d}t$.

**Solution**

$$\tau = \frac{L}{r} = \frac{0{,}50}{5{,}0} = 0{,}10\ \text{s}$$

$$I_{max} = \frac{E}{r} = \frac{12}{5{,}0} = 2{,}4\ \text{A} \qquad i(\tau) = I_{max}(1 - e^{-1}) = 2{,}4 \times 0{,}632 = 1{,}52\ \text{A}$$

La tension aux bornes de la bobine (idéale) vaut $u_L = L\,\dfrac{\mathrm{d}i}{\mathrm{d}t}$ ; à $t = 0$, $u_L = E = 12$ V, puis elle décroît vers 0.

::: demonstration
**Données.** $L = 0{,}50$ H ; $r = 5{,}0$ Ω ; $E = 12$ V.

**On cherche.** $\tau$, $I_{max}$, $i(\tau)$.

**Raisonnement.** Démonstration directe : équation $L\,\mathrm{d}i/\mathrm{d}t + ri = E$, solution $i = I_{max}(1 - e^{-t/\tau})$, $\tau = L/r$.

**Conclusion.** $\tau = 0{,}10$ s ; $I_{max} = 2{,}4$ A ; $i(\tau) = 1{,}52$ A. Unités : s, A ✓.
:::

```python run
import math
L, r, E = 0.50, 5.0, 12.0
tau = L / r
Imax = E / r
print("tau = L/r =", format(tau, ".2f").replace(".", ","), "s ;  I_max =",
      format(Imax, ".1f").replace(".", ","), "A")
print("i(tau) =", format(Imax * (1 - math.exp(-1)), ".2f").replace(".", ","),
      "A")
```

## Exercice 4 — Fréquence de résonance et facteur de qualité

**Difficulté : 3/5**

Un circuit RLC série a $R = 20\ \Omega$, $L = 50\ \text{mH}$, $C = 20\ \text{µF}$. Calculer $f_0$, $Q$ et $\Delta f$. Le régime libre est-il pseudo-périodique ?

**Solution**

$L = 5{,}0 \times 10^{-2}\ \text{H}$ ; $C = 2{,}0 \times 10^{-5}\ \text{F}$.

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = \frac{1}{2\pi\sqrt{5{,}0 \times 10^{-2} \times 2{,}0 \times 10^{-5}}} = \frac{1}{2\pi\sqrt{10^{-6}}} = \frac{1{,}0 \times 10^{3}}{2\pi} = 159\ \text{Hz}$$

$$Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{20}\sqrt{\frac{5{,}0 \times 10^{-2}}{2{,}0 \times 10^{-5}}} = \frac{1}{20}\sqrt{2\,500} = \frac{50}{20} = 2{,}5$$

$$\Delta f = \frac{f_0}{Q} = \frac{159}{2{,}5} = 63{,}6\ \text{Hz}$$

$Q = 2{,}5 > 0{,}5$ : régime **pseudo-périodique** ✓.

::: demonstration
**Données.** $R = 20$ Ω ; $L = 50$ mH ; $C = 20$ µF.

**On cherche.** $f_0$, $Q$, $\Delta f$.

**Raisonnement.** Démonstration directe : $f_0 = 1/(2\pi\sqrt{LC})$, $Q = (1/R)\sqrt{L/C}$, $\Delta f = f_0/Q$, conversions mH/µF → SI avant.

**Conclusion.** $f_0 = 159$ Hz ; $Q = 2{,}5$ ; $\Delta f = 63{,}6$ Hz ; régime pseudo-périodique. Unités : Hz ✓.
:::

```python run
import math
R, L, C = 20.0, 50e-3, 20e-6
f0 = 1 / (2 * math.pi * math.sqrt(L * C))
Q = (1 / R) * math.sqrt(L / C)
print("f0 =", format(f0, ".0f").replace(".", ","), "Hz ;  Q =",
      format(Q, ".1f").replace(".", ","), ";  Delta f =",
      format(f0 / Q, ".1f").replace(".", ","), "Hz")
print("pseudo-periodique :", Q > 0.5)
```

## Exercice 5 — Résonance : intensité, puissance, bande passante

**Difficulté : 4/5**

Le circuit de l'exercice 4 est alimenté sous $U = 20\ \text{V}$ efficace, à fréquence variable.

1. Calculer $I_{max}$ à la résonance et la puissance $P$ délivrée.
2. Quelles sont les fréquences $f_1$ et $f_2$ des limites de la bande passante (à −3 dB) ?
3. Si la fréquence d'alimentation vaut $2f_0$, le circuit est-il inductif ou capacitif ?

**Solution**

1. $I_{max} = U/R = 20/20 = 1{,}0\ \text{A}$ ; $P = U^2/R = 400/20 = 20\ \text{W}$ (à la résonance, $\cos\varphi = 1$).

2. Bande passante centrée sur $f_0$ : $f_1 \approx f_0 - \Delta f/2 = 159 - 31{,}8 = 127$ Hz ; $f_2 \approx f_0 + \Delta f/2 = 191$ Hz. Le calcul exact donne 131 et 194 Hz : pour un $Q$ aussi petit, la courbe n'est pas tout à fait symétrique.

3. À $2f_0$ : $L\omega > 1/(C\omega)$ (la réactance inductive domine), donc $\varphi > 0$ : le circuit est **inductif** (le courant est en retard sur la tension) ✓.

::: demonstration
**Données.** $R = 20$ Ω ; $U = 20$ V ; $f_0 = 159$ Hz ; $\Delta f = 63{,}6$ Hz.

**On cherche.** $I_{max}$, $P$, $f_1$, $f_2$, le caractère à $2f_0$.

**Raisonnement.** Démonstration directe : à la résonance $I_{max} = U/R$, $P = U^2/R$, $\varphi = 0$ ; bande passante centrée ; comparaison de $L\omega$ et $1/(C\omega)$.

**Conclusion.** $I_{max} = 1{,}0$ A ; $P = 20$ W ; bande [127 ; 191] Hz ; inductif à $2f_0$. Unités : A, W, Hz ✓.
:::

```python run
R, U = 20.0, 20.0
f0, df = 159.0, 63.6
print("I_max =", format(U / R, ".1f").replace(".", ","), "A ;  P =",
      format(U ** 2 / R, ".0f").replace(".", ","), "W")
print("bande : [", format(f0 - df / 2, ".0f").replace(".", ","), ";",
      format(f0 + df / 2, ".0f").replace(".", ","), "] Hz")
import math
w = 2 * 2 * math.pi * f0
print("a 2f0 : L.w =", format(50e-3 * w, ".0f").replace(".", ","),
      "ohm > 1/(C.w) =", format(1 / (20e-6 * w), ".1f").replace(".", ","),
      "ohm -> inductif")
```

## Exercice 6 — Conversions SI en électricité

**Difficulté : 4/5**

Un circuit RLC a $R = 5{,}0\ \Omega$, $L = 2{,}2\ \text{mH}$, $C = 4{,}7\ \text{µF}$, alimenté sous $U = 12\ \text{V}$ à $f = 5{,}0\ \text{kHz}$.

1. Convertir $L$, $C$, $f$ en unités SI.
2. Calculer la fréquence de résonance $f_0$. La fréquence d'alimentation est-elle proche de la résonance ?
3. Calculer l'énergie stockée dans la bobine quand $i = 3{,}0\ \text{A}$, et dans le condensateur quand $u_C = 12\ \text{V}$.

**Solution**

1. $L = 2{,}2 \times 10^{-3}\ \text{H}$ ; $C = 4{,}7 \times 10^{-6}\ \text{F}$ ; $f = 5{,}0 \times 10^{3}\ \text{Hz}$.

2. $f_0 = \dfrac{1}{2\pi\sqrt{2{,}2 \times 10^{-3} \times 4{,}7 \times 10^{-6}}} = \dfrac{1}{2\pi\sqrt{1{,}034 \times 10^{-8}}} = \dfrac{1}{2\pi \times 1{,}017 \times 10^{-4}} = 1{,}56 \times 10^{3}\ \text{Hz} = 1{,}56\ \text{kHz}$. La fréquence d'alimentation (5,0 kHz) est à $3{,}2 f_0$ : **loin de la résonance** ✓ (pas de surintensité).

3. $E_L = \frac{1}{2} L i^2 = \frac{1}{2} \times 2{,}2 \times 10^{-3} \times 9 = 9{,}9 \times 10^{-3}\ \text{J} = 9{,}9\ \text{mJ}$ ; $E_C = \frac{1}{2} C u_C^2 = \frac{1}{2} \times 4{,}7 \times 10^{-6} \times 144 = 3{,}4 \times 10^{-4}\ \text{J} = 0{,}34\ \text{mJ}$.

::: demonstration
**Données.** $R = 5$ Ω ; $L = 2{,}2$ mH ; $C = 4{,}7$ µF ; $U = 12$ V ; $f = 5{,}0$ kHz ; $i = 3{,}0$ A.

**On cherche.** Conversions SI, $f_0$, $E_L$, $E_C$.

**Raisonnement.** Démonstration directe : conversions mH/µF/kHz → SI avant, $f_0 = 1/(2\pi\sqrt{LC})$, $E_L = \frac{1}{2}Li^2$, $E_C = \frac{1}{2}Cu^2$.

**Conclusion.** $f_0 = 1{,}56$ kHz (loin de 5,0 kHz) ; $E_L = 9{,}9$ mJ ; $E_C = 0{,}34$ mJ. Unités : H, F, Hz, J ✓.
:::

```python run
import math
L, C, f = 2.2e-3, 4.7e-6, 5.0e3
f0 = 1 / (2 * math.pi * math.sqrt(L * C))
print("f0 =", format(f0, ".0f").replace(".", ","), "Hz =",
      format(f0 / 1000, ".2f").replace(".", ","), "kHz (alim a", f / 1000,
      "kHz : loin de la resonance)")
print("E_L =", format(0.5 * L * 3.0 ** 2 * 1000, ".1f").replace(".", ","),
      "mJ ;  E_C =", format(0.5 * C * 12 ** 2 * 1000, ".2f").replace(".", ","),
      "mJ")
```

## Exercice 7 — Protéger le convoyeur de la cellule de palettisation contre la résonance (exercice pivot : filtre RLC en atelier)

**Difficulté : 5/5**

L'alimentation à découpage 24 V du convoyeur 48 W de la cellule de palettisation (robot à ventouses, automate M221) hache la tension à la fréquence $f_{dec} = 20\ \text{kHz}$. Son filtre de sortie est un RLC série de $R = 8{,}0\ \Omega$ et $L = 47\ \text{mH}$.

Le convoyeur se branche aux bornes du condensateur. On étudie le filtre seul, convoyeur débranché. On choisit le condensateur $C$ pour que la fréquence de résonance $f_0$ soit **10 fois plus basse** que $f_{dec}$ (pour que la composante à 20 kHz soit fortement atténuée).

![1. La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) alimentée en 24 V par une alimentation à découpage à 20 kHz, suivie du filtre RLC (R = 8 Ω, L = 47 mH, C = 0,135 µF). 2. Le bilan : f₀ = 2,0 kHz (10 fois sous 20 kHz), Q = 74, Δf = 27 Hz ; courbe I(f) : le pic étroit à 2,0 kHz est loin de 20 kHz, la composante de découpage est atténuée ; pire cas à la résonance : I_max = 3,0 A, P = 72 W > 48 W ; décision : C = 0,135 µF convient](img/09-pivot-alimentation.svg)

**Rappel.** L'oscillateur mécanique et sa période propre $T_0 = 2\pi\sqrt{m/k}$ ont été vus au [chapitre 5](05-mouvement-newton-oscillateurs.md) (analogie $L \leftrightarrow m$, $1/C \leftrightarrow k$). L'énergie stockée $E_C = \frac{1}{2}Cu^2$ et $E_L = \frac{1}{2}Li^2$ dans ce chapitre ; le bilan de puissance du convoyeur sera fait au [chapitre 10](10-thermodynamique-bilans.md).

1. Quelle valeur de $C$ faut-il choisir pour avoir $f_0 = f_{dec}/10 = 2{,}0\ \text{kHz}$ ?
2. Calculer $Q$ et $\Delta f$ pour ce choix.
3. Calculer $I_{max}$ si une composante de 24 V efficace apparaissait à $f_0$ (pire cas), et la puissance dissipée $P = U^2/R$. Comparer à la puissance nominale du convoyeur (48 W).
4. Décision : ce filtre protège-t-il le convoyeur ? Que se passerait-il si on choisissait $C$ tel que $f_0 = 20\ \text{kHz}$ (résonance avec le découpage) ?

**Solution**

1. **Choix de C.** $f_0 = \dfrac{1}{2\pi\sqrt{LC}}$ donne $C = \dfrac{1}{4\pi^2 L f_0^2}$ :

$$C = \frac{1}{4\pi^2 \times 47 \times 10^{-3} \times (2{,}0 \times 10^{3})^2} = \frac{1}{7{,}42 \times 10^{6}} = 1{,}35 \times 10^{-7}\ \text{F} \approx 0{,}135\ \text{µF}$$

2. **Q et Δf.** Avec $f_0 = 2{,}0\ \text{kHz}$, la réactance de la bobine à la résonance vaut $L\omega_0 = 2\pi f_0 L = 2\pi \times 2000 \times 0{,}047 = 591\ \Omega$, d'où :

$$Q = \frac{L\omega_0}{R} = \frac{591}{8{,}0} = 73{,}8 \qquad \Delta f = \frac{f_0}{Q} = \frac{2000}{73{,}8} = 27\ \text{Hz}$$

(Vérification par l'autre formule : $Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{8}\sqrt{\frac{0{,}047}{1{,}35 \times 10^{-7}}} = \frac{591}{8} = 73{,}8$ ✓, même valeur.)

3. **Pire cas à la résonance.** Si une composante de 24 V efficace apparaissait à $f_0$ :

$$I_{max} = \frac{U}{R} = \frac{24}{8{,}0} = 3{,}0\ \text{A} \qquad P = \frac{U^2}{R} = \frac{576}{8{,}0} = 72\ \text{W}$$

$72\ \text{W} > 48\ \text{W}$ (puissance nominale du convoyeur) : une résonance avec le découpage serait dangereuse.

4. **Décision.** Avec $C = 0{,}135\ \text{µF}$, on a $f_0 = 2{,}0\ \text{kHz} \ll f_{dec} = 20\ \text{kHz}$ et la bande passante ne fait que 27 Hz autour de $f_0$ : la composante de découpage à 20 kHz est très atténuée. Aux bornes du condensateur, elle est divisée par $(20/2{,}0)^2 - 1 = 99$. Le convoyeur reçoit une tension presque continue. **Ce filtre convient.** Si l'on choisissait $C$ tel que $f_0 = 20\ \text{kHz}$ (résonance avec le découpage), la surintensité atteindrait 3,0 A pour 72 W. La résistance du filtre surchauffe et le convoyeur reçoit une forte surtension. Il faut donc **régler $f_0$ loin de $f_{dec}$**.

::: demonstration
**Données.** $f_{dec} = 20$ kHz ; $R = 8{,}0\ \Omega$ ; $L = 47$ mH ; objectif $f_0 = f_{dec}/10 = 2{,}0$ kHz ; $U = 24$ V (pire cas à la résonance).

**On cherche.** $C$, $Q$, $\Delta f$, $I_{max}$, $P$, la décision.

**Raisonnement.** Démonstration directe : $C = 1/(4\pi^2 L f_0^2)$, $Q = L\omega_0/R = (1/R)\sqrt{L/C}$, $\Delta f = f_0/Q$, $I_{max} = U/R$, $P = U^2/R$ ; comparaison à la puissance nominale 48 W.
**Étape 1, C.** $C = 1/(4\pi^2 \times 0{,}047 \times (2000)^2) = 1{,}35 \times 10^{-7}\ \text{F} = 0{,}135\ \text{µF}$.
**Étape 2, Q et Δf.** $Q = 2\pi f_0 L/R = 73{,}8$ ; $\Delta f = 27$ Hz.
**Étape 3, pire cas.** $I_{max} = 3{,}0$ A ; $P = 72$ W > 48 W.

**Conclusion.** C = 0,135 µF : $f_0 = 2{,}0$ kHz, loin de 20 kHz, le convoyeur est protégé. Unités : F, Hz, A, W ✓.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)
:::

```python run
import math
R, L, f_dec = 8.0, 47e-3, 20e3
f0 = f_dec / 10
C = 1 / (4 * math.pi ** 2 * L * f0 ** 2)
Q = 2 * math.pi * f0 * L / R
df = f0 / Q
U = 24.0
print("C =", format(C * 1e6, ".3f").replace(".", ","), "µF ;  f0 =",
      format(f0 / 1000, ".1f").replace(".", ","), "kHz")
print("Q =", format(Q, ".1f").replace(".", ","), ";  Delta f =",
      format(df, ".1f").replace(".", ","), "Hz")
print("pire cas a f0 : I_max =", format(U / R, ".1f").replace(".", ","),
      "A ;  P =", format(U ** 2 / R, ".0f").replace(".", ","),
      "W (> 48 W : dangereux)")
```

**Sur le schéma.**

- **Interprétation.** La courbe $I(f)$ (panneau 2) montre le pic étroit à $f_0 = 2{,}0\ \text{kHz}$ ($Q = 74$, $\Delta f = 27$ Hz). La fréquence de découpage 20 kHz en est très éloignée : la composante alternative est atténuée, le convoyeur 48 W reçoit du 24 V continu ✓.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien vaut $\tau$ pour 1,0 kΩ et 100 µF ?
2. Où en est la charge après une durée $\tau$ ?
3. Quand considère-t-on la charge terminée ?
4. Qu'est-ce qui limite le courant à la résonance ?
5. Pourquoi éloigne-t-on la fréquence de résonance de la fréquence de découpage ?

**Solution**

1. $1\,000 \times 100 \times 10^{-6} = 0{,}10\,\text{s}$. À revoir : [Régime transitoire RC : τ = RC et u_C(t) = E(1 − e^(−t/τ))](#regime-transitoire-rc-rc-et-u-c-t-e-1-e-t).
2. À 63 % de la tension finale. À revoir : [Le régime transitoire : le condensateur se charge](#le-regime-transitoire-le-condensateur-se-charge).
3. Après $5\tau$ environ : plus de 99 %. À revoir : [Le régime transitoire : le condensateur se charge](#le-regime-transitoire-le-condensateur-se-charge).
4. La résistance : $I_{max} = U/R$. À revoir : [Pièges classiques](#pieges-classiques).
5. Pour que le filtre atténue les ondulations au lieu de les amplifier. À revoir : [Exercice 7 — Protéger le convoyeur de la cellule de palettisation contre la résonance (exercice pivot : filtre RLC en atelier)](#exercice-7-proteger-le-convoyeur-de-la-cellule-de-palettisation-contre-la-resonance-exercice-pivot-filtre-rlc-en-atelier).

## L'essentiel

- Régime transitoire RC (charge du condensateur) :
  - $\boldsymbol{\tau = RC \qquad u_C(t) = E\left(1 - e^{-t/\tau}\right) \qquad E_C = \frac{1}{2}Cu_C^2}$
- Circuit RL : $\tau = L/R$, $u_L = L\,\mathrm{d}i/\mathrm{d}t$, $E_L = \frac{1}{2}Li^2$.
- Oscillateur RLC libre (analogie mécanique $L \leftrightarrow m$, $1/C \leftrightarrow k$) :
  - $\boldsymbol{T \approx 2\pi\sqrt{LC}}$ (régime pseudo-périodique si $Q > 1/2$)
- Résonance en régime sinusoïdal forcé :
  - $\boldsymbol{f_0 = \dfrac{1}{2\pi\sqrt{LC}} \qquad Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}} = \dfrac{L\omega_0}{R} \qquad \Delta f = \dfrac{f_0}{Q} \qquad I_{max} = \dfrac{U}{R} \qquad P = \dfrac{U^2}{R}}$
- Puissance en régime sinusoïdal : $P = UI\cos\varphi$ (maximale à la résonance, où $\varphi = 0$).
- Image mentale : le condensateur et la bobine échangent de l'énergie comme la masse et le ressort. À la bonne fréquence, l'alimentation « pousse » au bon moment et l'amplitude croît jusqu'à la limite fixée par $R$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Constante de temps RC / RL | $\tau = RC$ ; $\tau = L/R$ | Exercice 1, exercice 3 |
| Énergie stockée | $E_C = \frac{1}{2}Cu^2$ ; $E_L = \frac{1}{2}Li^2$ | Exercice 2, exercice 6 |
| Fréquence de résonance RLC | $f_0 = 1/(2\pi\sqrt{LC})$ (L en H, C en F) | Exemple travaillé, exercice 4 |
| Facteur de qualité, bande passante | $Q = \frac{1}{R}\sqrt{L/C}$ ; $\Delta f = f_0/Q$ | Exercices 4, 5, 7 |
| Intensité et puissance à la résonance | $I_{max} = U/R$ ; $P = U^2/R$ | Exercice 5, exercice 7 |
| Puissance en sinusoïdal | $P = UI\cos\varphi$ | Les formules |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : circuit RC et temps caractéristique.
- [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf) : charge d'un condensateur et constante de temps.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Energy Stored on a Capacitor » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/capeng.html) : énergie stockée dans un condensateur.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « RLC Series Circuit » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/rlcser.html) : impédance d'un circuit RLC série.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Resonant RLC Circuits » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/serres.html) : résonance et facteur de qualité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — ScienceClic (Alessandro Roussel) : circuit RLC et résonance](https://www.youtube.com/results?search_query=circuit+RLC+resonance+ScienceClic)
- [YouTube — régime transitoire RC, constante de temps τ = RC, terminale](https://www.youtube.com/results?search_query=regime+transitoire+RC+constante+temps+tau+terminale)
- [YouTube — résonance RLC, f₀ = 1/(2π√LC), facteur de qualité, terminale](https://www.youtube.com/results?search_query=resonance+RLC+facteur+qualite+bande+passante+terminale)
- [YouTube — puissance en régime sinusoïdal, P = UI cos φ, terminale](https://www.youtube.com/results?search_query=puissance+regime+sinusoidal+cos+phi+terminale)
