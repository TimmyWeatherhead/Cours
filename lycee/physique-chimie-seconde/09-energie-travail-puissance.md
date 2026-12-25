---
id: Timmy-PHY-2DE-ETRA-001
titre: Énergie — travail d'une force, puissance, énergie cinétique et potentielle, conservation, rendement
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, énergie, travail W = Fd cos alpha, joule, puissance W = J/s, watt, énergie cinétique, énergie potentielle, conservation, rendement, kWh]
ordre: 9
resume: L'énergie se mesure en joules (J = N·m). Le travail d'une force vaut W = F·d·cos α ; la puissance P = W/Δt (en watts). Un objet en mouvement a une énergie cinétique Ec = ½mv² ; en hauteur, une énergie potentielle Epp = m·g·z. En chute libre, Ec + Epp se conserve. Toute conversion a un rendement η = utile/absorbée ≤ 1.
---

> **Fil rouge 1 (linéarité) et 2 (grandeurs SI)** · **Vient de** : [forces et poids P = m·g](08-forces-inertie-gravitation.md) · [mouvement : v² = 2gh en chute libre](07-mouvement-referentiels-vitesse.md) · [énergie, conversions, rendement — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) (kWh, MJ) · **Sert à** : [électricité : E = P·t en J et kWh](11-electricite-courant-continu.md) · [ondes transportent de l'énergie](10-ondes-signaux-lumiere.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Mouvement et interactions » : force modélisant une action, poids, chute libre à une dimension ; ces notions servent ici de point de départ

> **Au-delà du programme** · le travail d'une force, l'énergie cinétique, l'énergie potentielle de pesanteur et le rendement sont au programme de la spécialité de première. Ce chapitre fait le pont avec l'énergie vue au collège.

**À la fin de ce cours, vous saurez :**

- calculer le travail d'une force (exercice 1) ;
- calculer une énergie potentielle et une énergie cinétique (exercices 2 et 5) ;
- lire la conservation de l'énergie sur un graphique (exercice 3) ;
- passer des kWh aux joules avec un rendement (exercice 4) ;
- choisir la bonne formule et généraliser (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Travail et puissance

Quand le chariot soulève la palette, il exerce une force $\vec{F}$ sur un déplacement $\vec{d}$ : il fournit un **travail** (en joules) :

$$W = F \times d \times \cos\alpha$$

où $\alpha$ est l'angle entre $\vec{F}$ et $\vec{d}$. La **puissance** dit à quelle vitesse ce travail est fourni : $P = W/\Delta t$ (en watts, W = J/s).

::: facile
L'énergie se mesure en joules (J).
1 J = 1 N·m.
Travail : W = F·d·cos α.
Puissance : P = W/Δt (en W = J/s).
Si α = 90°, cos α = 0 : le travail vaut 0.
:::

## Énergies cinétique et potentielle

Un objet en mouvement possède une **énergie cinétique** $E_c = \frac{1}{2} m v^2$ ; un objet en hauteur possède une **énergie potentielle de pesanteur** $E_{pp} = m\,g\,z$ (z = altitude, référence à z = 0). En chute libre (seul le poids travaille), **l'énergie mécanique se conserve** : $E_c + E_{pp} = \text{constante}$ — ce que la palette perd en Epp, elle le gagne en Ec.

::: facile
L'énergie cinétique vient de la vitesse.
L'énergie potentielle vient de la hauteur.
Les deux se mesurent en joules (J).
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Travail d'une force | $W$ | $W = F\,d\cos\alpha$ | J = N·m |
| Puissance | $P$ | $P = \dfrac{W}{\Delta t}$ | W = J/s |
| Énergie cinétique | $E_c$ | $E_c = \dfrac{1}{2} m v^2$ | J |
| Énergie potentielle | $E_{pp}$ | $E_{pp} = m\,g\,z$ | J |
| Conservation (chute libre) | — | $E_c + E_{pp} = \text{constante}$ | J |
| Rendement | $\eta$ | $\eta = \dfrac{E_{utile}}{E_{absorbée}} \leq 1$ | sans unité |

## Le regard du Système international

- Le **joule (J)** est l'unité SI d'énergie : $1\,J = 1\,N\cdot m = 1\,kg\cdot m^2/s^2$. Le **watt (W)** : $1\,W = 1\,J/s$. Le kWh (hors SI, très usuel) : $1\,kWh = 3{,}6 \times 10^{6}\,J = 3{,}6\,MJ$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Conversions avant le calcul : 8 h = 28 800 s ; 1,5 kW = 1500 W ; d en m, F en N.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $W = F d \cos\alpha$ | N × m × sans unité | J ✓ |
| $P = W/\Delta t$ | J / s | W ✓ |
| $E_c = \frac{1}{2} m v^2$ | kg × (m/s)² = kg·m²/s² | J ✓ |
| $E_{pp} = m g z$ | kg × (m/s²) × m | J ✓ |
| $E = P t$ | W × s (ou kW × h = kWh) | J ✓ |
| $\eta = E_u/E_a$ | J / J | sans unité ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["8 · Poids P = m·g"] --> B["9 · Énergie :<br/>W = Fd cos α, P = W/dt,<br/>Ec, Epp, conservation, η"]
    T["Énergie kWh, rendement<br/>(3e techno, ch. 6)"] --> B
    B --> C["11 · Électricité :<br/>P = UI, E = P.t en J et kWh"]
    B --> D["10 · Ondes :<br/>transportent de l'énergie"]
```

Le chapitre 8 donnait le poids ; ce chapitre en fait de l'énergie : soulever = fournir un travail W = P·z = m·g·z (l'Epp). En 3e technologie, vous avez manié kWh et rendement ; on les retrouve ici en SI (J, W). Le chapitre 11 appliquera E = P·t au courant électrique.

# Exemple travaillé

**Lever une palette de 240 kg de z = 1,5 m, puis la laisser tomber.**

**Étape 1, la force à exercer.** Pour soulever à vitesse constante, $F = P = m\,g = 240 \times 9{,}81 = 2354{,}4\,N$ (vers le haut).

**Étape 2, le travail fourni.** $\alpha = 0$ (F et d même direction), donc $W = F\,d\cos 0 = 2354{,}4 \times 1{,}5 \times 1 = 3531{,}6\,J$. **Chemin 2** : ce travail s'accumule en énergie potentielle, $E_{pp} = m\,g\,z = 240 \times 9{,}81 \times 1{,}5 = 3531{,}6\,J$ ✓ (W = ΔEpp).

**Étape 3, la puissance du chariot.** Levée en $\Delta t = 4{,}0\,s$ : $P = W/\Delta t = 3531{,}6/4{,}0 = 882{,}9\,W$.

**Étape 4, la chute : conservation.** En chute libre, $E_c + E_{pp} = 3531{,}6\,J$ à chaque instant. À l'arrivée ($z = 0$) : $E_c = 3531{,}6\,J$, donc $v = \sqrt{2E_c/m} = \sqrt{2 \times 9{,}81 \times 1{,}5} = 5{,}4249\,m/s$ (retrouve $v^2 = 2gh$, chapitre 7) ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
g = 9.81
m, z = 240.0, 1.5
P = m * g
W = P * z
print("P = m.g =", fr(P, 1), "N ; W = F.d = P.z =", fr(W, 1), "J")
print("chemin 2 : Epp = m.g.z =", fr(m * g * z, 1), "J (identique)")
print("puissance : P = W/dt =", fr(W / 4.0, 1), "W (levée en 4,0 s)")
v = math.sqrt(2 * g * z)
print("chute : v = (2gz)^0,5 =", fr(v, 4), "m/s ; Ec = 0,5.m.v^2 =",
      fr(0.5 * m * v * v, 1), "J = Epp perdue")
```

![Schéma du travail : F = 36 N, d = 2,0 m, α = 30° → W = 36 × 2,0 × cos 30° = 62,35 J](img/09-travail-force.svg)

![Bilan de la chute de la palette : Epp = m·g·z descend de 3531,6 J à 0, Ec monte de 0 à 3531,6 J, somme constante 3531,6 J ; à z = 0, v = 5,4249 m/s](img/09-bilan-chute.svg)

**Sur le graphe.**

- **Deux droites qui se croisent.** La chute se lit de droite ($z = 1{,}5\,m$) à gauche ($z = 0$). Epp (bleue) passe alors de 3531,6 J à 0, et Ec (verte) de 0 à 3531,6 J.
- **La somme (orange) est horizontale.** On a $E_c + E_{pp} = 3531{,}6\,J$ à chaque altitude — c'est la conservation de l'énergie mécanique en chute libre.
- **Interprétation.** À mi-hauteur ($z = 0{,}75\,m$), Epp = Ec = 1765,8 J.

**Étape 5, interpréter.** Le travail du poids en chute vaut $W = m\,g\,h = 3531{,}6\,J$ : il transforme l'Epp en Ec. Sans frottement, rien ne se perd.

# Pièges classiques

> **Piège classique** : oublier le cos α. W = F·d·cos α, pas F·d. Si la force est perpendiculaire au déplacement (α = 90°), W = 0 : porter un carton horizontalement ne fournit aucun travail (la force est verticale, le déplacement horizontal). **Détection** : mesurer l'angle entre F et d.

> **Piège n°2** : confondre travail et énergie. Le travail W (J) est un **transfert** d'énergie ; l'énergie Ec ou Epp (J) est un **stock**. W = ΔE. **Détection** : W s'accompagne d'une force et d'un déplacement.

> **Piège n°3** : kW et kWh. La facture compte des kWh (énergie) ; la plaque signalétique donne des kW (puissance). $E = P\,t$ exige des unités cohérentes : W × s = J, kW × h = kWh. **Détection** : convertir avant (1,5 kW = 1500 W ; 8 h = 28 800 s).

> **Piège n°4** : oublier le ½ dans Ec. $E_c = \frac{1}{2} m v^2$, pas $m v^2$. **Détection** : refaire le calcul de l'exemple (v = 5,4249 m/s → Ec = 3531,6 J).

> **Piège n°5** : inverser le rendement. $\eta = E_{utile}/E_{absorbée}$ ≤ 1 (même définition qu'en 3e technologie). **Détection** : η ≤ 1 toujours.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Travail d'une force

**Difficulté : 1/5**

Une force de 50 N déplace un objet de 4,0 m.

1. Travail si la force est dans le sens du déplacement (α = 0°) ?
2. Travail si la force est perpendiculaire (α = 90°) ?

**Solution.** 1. $W = 50 \times 4{,}0 \times \cos 0° = 200{,}0\,J$. 2. $W = 50 \times 4{,}0 \times \cos 90° = 0\,J$ (cos 90° = 0).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
for alpha in (0, 90):
    print("alpha =", alpha, "° : W = 50 x 4,0 x cos =",
          fr(50 * 4.0 * math.cos(math.radians(alpha)), 1), "J")
```

::: demonstration
**Données.** Force $F$, déplacement $d$, angle $\alpha$.

**On cherche.** $W$.

**Raisonnement.** Démonstration directe : définition du travail : seule la composante de $\vec{F}$ selon $\vec{d}$ travaille : $F\cos\alpha \times d$.

**Conclusion.** $W = F\,d\cos\alpha$. Analyse d'unités : N × m = J ✓ (cos sans unité).
:::

## Exercice 2 — Énergie potentielle

**Difficulté : 2/5**

Un carton de 12 kg est posé à z = 2,0 m au-dessus du sol (référence z = 0). Calculer son Epp. Et à z = 0 ?

**Solution.** $E_{pp} = m\,g\,z = 12 \times 9{,}81 \times 2{,}0 = 235{,}44\,J$ ; à z = 0, $E_{pp} = 0$ (référence choisie).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
g = 9.81
print("carton 12 kg à z = 2,0 m : Epp = m.g.z =", fr(12 * g * 2.0, 2),
      "J ; à z = 0 : Epp = 0 J (référence)")
```

::: demonstration
**Données.** Masse $m$, altitude $z$, référence $z = 0$.

**On cherche.** $E_{pp}$.

**Raisonnement.** Démonstration directe : L'Epp mesure le travail que le poids fournirait en ramenant l'objet à la référence : $E_{pp} = m\,g\,z$.

**Conclusion.** $E_{pp} = m\,g\,z$. Analyse d'unités : kg × m/s² × m = J ✓.
:::

## Exercice 3 — Lecture du graphe Ec + Epp

**Difficulté : 3/5**

Sur le graphe de l'exemple (chute de la palette) :

1. Lire Epp et Ec à $z = 0{,}75\,m$.
2. Vérifier la conservation à cette altitude.

**Solution.** 1. Epp = 240 × 9,81 × 0,75 = 1765,8 J ; Ec = 3531,6 − 1765,8 = 1765,8 J. 2. Somme = 3531,6 J ✓ (constante).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
g, m, h = 9.81, 240.0, 1.5
for z in (0.0, 0.75, 1.5):
    epp = m * g * z
    ec = m * g * h - epp
    print("z =", fr(z, 2), "m : Epp =", fr(epp, 1), "J ; Ec =", fr(ec, 1),
          "J ; somme =", fr(epp + ec, 1), "J")
```

::: demonstration
**Données.** Chute libre de hauteur $h$, masse $m$, altitude $z$.

**On cherche.** $E_c(z)$ et $E_{pp}(z)$.

**Raisonnement.** Démonstration directe : conservation : $E_c + E_{pp} = m\,g\,h$ ; $E_{pp} = m\,g\,z$ ; donc $E_c = m\,g\,(h - z)$.

**Conclusion.** $E_{pp}(z) = m\,g\,z$ et $E_c(z) = m\,g\,(h-z)$ ; somme $= m\,g\,h$ constante. Analyse d'unités : J ✓.
:::

## Exercice 4 — Pivot SI inter-matières : bilan kWh du moteur

**Difficulté : 4/5**

Le moteur du convoyeur absorbe $P = 1{,}5\,kW$ pendant $t = 8\,h$ (lien [énergie, kWh, rendement — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)), avec un rendement $\eta = 0{,}75$. Calculer l'énergie absorbée en kWh, en MJ et en J (formule $E = P\,t$ remontée si besoin, [équations 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)). Calculer ensuite l'énergie utile. Combien de palettes de 3531,6 J permet-elle de lever ?

**Solution.** $E = 1{,}5 \times 8 = 12{,}0\,kWh = 43{,}2\,MJ = 43 200 000\,J$. $E_{utile} = 0{,}75 \times 12 = 9{,}0\,kWh = 32{,}4\,MJ$. Nombre de palettes : $32 400 000 / 3531{,}6 \approx 9174{,}3$ (théorique).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_kW, t_h = 1.5, 8.0
E_kWh = P_kW * t_h
print("E = P.t =", fr(E_kWh, 1), "kWh =", fr(E_kWh * 3.6, 1), "MJ =",
      format(int(E_kWh * 3.6e6), ",d").replace(",", " "), "J")
eta = 0.75
Eu = E_kWh * eta
print("E utile = eta.E =", fr(Eu, 1), "kWh =", fr(Eu * 3.6, 1), "MJ")
print("palettes :", fr(Eu * 3.6e6 / 3531.6, 1))
```

![Bilan du moteur : 12,0 kWh = 43,2 MJ = 43 200 000 J absorbés ; η = 0,75 → 9,0 kWh = 32,4 MJ utiles ; 3,0 kWh de pertes ; ≈ 9174 palettes de 3531,6 J](img/09-kwh-rendement.svg)

**Sur le graphe.**

- **Interprétation.** Les 12,0 kWh absorbés se partagent en 9,0 kWh utiles et 3,0 kWh de pertes (chaleur) : η = 9,0/12,0 = 0,75 ✓.

::: demonstration
**Données.** Puissance $P$, durée $t$, rendement $\eta$.

**On cherche.** $E_a$, $E_u$.

**Raisonnement.** Démonstration directe : $E_a = P\,t$ (W×s = J, ou kW×h = kWh) ; $\eta = E_u/E_a$ donc $E_u = \eta\,E_a$.

**Conclusion.** $E_a = P t$, $E_u = \eta\, P\, t$, pertes $= (1-\eta) P t$. Analyse d'unités : W×s = J ; kWh × 3,6 MJ/kWh = MJ ✓.
:::

## Exercice 5 — Énergie cinétique

**Difficulté : 2/5**

1. Ec d'un carton de 12 kg lancé à v = 1,20 m/s (vitesse du convoyeur) ?
2. À quelle vitesse faudrait-il lancer la palette de 240 kg pour qu'elle ait Ec = 3531,6 J ?

**Solution.** 1. $E_c = \frac{1}{2} \times 12 \times 1{,}20^2 = 8{,}64\,J$. 2. $v = \sqrt{2E_c/m} = \sqrt{2 \times 3531{,}6/240} = 5{,}4249\,m/s$ (c'est la vitesse de chute de l'exemple ✓).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
m = 12.0
v = 1.2
Ec = 0.5 * m * v * v
print("carton à 1,20 m/s : Ec = 0,5.m.v^2 =", fr(Ec, 2), "J")
v2 = math.sqrt(2 * 3531.6 / 240.0)
print("si Ec = 3531,6 J (palette) : v = (2Ec/m)^0,5 =", fr(v2, 4), "m/s")
```

::: demonstration
**Données.** Masse $m$, vitesse $v$, ou énergie $E_c$.

**On cherche.** $E_c$ ou $v$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2} m v^2$ ; inversée : $v = \sqrt{2E_c/m}$.

**Conclusion.** $E_c = \frac{1}{2} m v^2$, $v = \sqrt{2E_c/m}$. Analyse d'unités : kg × (m/s)² = J ; √(J/kg) = m/s ✓.
:::

## Exercice 6 — Tableau récapitulatif

**Difficulté : 3/5**

Compléter :

| Situation | Grandeur | Valeur |
|---|---|---|
| F = 50 N, d = 4,0 m, α = 0° | travail W | ? |
| W = 3531,6 J en Δt = 4,0 s | puissance P | ? |
| carton 12 kg à z = 2,0 m | Epp | ? |
| carton 12 kg à v = 1,20 m/s | Ec | ? |

**Solution.** W = 200,00 J ; P = 882,90 W ; Epp = 235,44 J ; Ec = 8,64 J.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
g = 9.81
rows = [("pesée : F = 50 N, d = 4,0 m, alpha = 0", 50 * 4.0 * math.cos(0), "J de travail"),
        
        ("moteur : W = 3531,6 J en 4,0 s", 3531.6 / 4.0, "W de puissance"),
        ("carton 12 kg à z = 2,0 m", 12 * g * 2.0, "J d'Epp"),
        ("carton 12 kg à v = 1,20 m/s", 0.5 * 12 * 1.2**2, "J d'Ec")]
for nom, v, unite in rows:
    print(nom, "->", fr(v, 2), unite)
```

::: demonstration
**Données.** Les quatre formules du chapitre.

**On cherche.** Les valeurs.

**Raisonnement.** Démonstration directe : $W = Fd\cos\alpha$, $P = W/\Delta t$, $E_{pp} = mgz$, $E_c = \frac{1}{2}mv^2$.

**Conclusion.** Voir tableau. Analyse d'unités : J, W ✓.
:::

## Exercice 7 — Généralisation littérale : conservation et rendement

**Difficulté : 5/5**

1. Chute libre d'un objet de masse $m$ depuis la hauteur $h$ : exprimer $E_{pp}(z)$, $E_c(z)$ et montrer que $E_c + E_{pp}$ est constante.
2. Une machine absorbe $E_a$ avec un rendement $\eta$ : exprimer $E_u$ et les pertes.
3. Application : retrouver l'exemple (palette 240 kg, h = 1,5 m) et le bilan moteur (12 kWh, η = 0,75).
4. Ouverture vers le chapitre 11 : en électricité, $E = P\,t = U\,I\,t$ en joules (et kWh).

**Solution.**

1. $E_{pp}(z) = m\,g\,z$ ; $E_c(z) = m\,g\,(h-z)$ ; somme $= m\,g\,h$ (constante) — application : 3531,6 J à chaque instant.
2. $E_u = \eta\,E_a$ ; pertes $= (1-\eta)\,E_a$ — application : 9,0 kWh utiles, 3,0 kWh perdus.
3. Voir run ci-dessous.
4. Chapitre 11.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
g = 9.81
m, h = 240.0, 1.5
# conservation en chute libre : Ec + Epp = m g h
for z in (h, h / 2, 0.0):
    epp = m * g * z
    ec = m * g * (h - z)
    print("z =", fr(z, 2), ": Ec + Epp =", fr(ec + epp, 1), "J (constant)")
print("rendement general : eta = E_utile / E_absorbee =", fr(0.75, 2), "<= 1")
```

::: demonstration
**Données.** Chute libre (masse $m$, hauteur $h$, altitude $z$) ; machine de rendement $\eta$.

**On cherche.** Les lois de conservation et de rendement.

**Raisonnement.** Démonstration directe : en chute libre, seul le poids travaille et il ne dissipe pas : $E_c + E_{pp} = m\,g\,h$. Pour la machine : $\eta = E_u/E_a \leq 1$.

**Conclusion.** $E_c(z) = m\,g\,(h-z)$, $E_{pp}(z) = m\,g\,z$, $E_u = \eta E_a$, pertes $= (1-\eta)E_a$. Analyse d'unités : J ; sans unité ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quand une force ne travaille-t-elle pas ?
2. La vitesse double. Que devient l'énergie cinétique ?
3. Combien de joules dans 1 kWh ?
4. En chute libre, que devient l'énergie potentielle perdue ?
5. Un moteur absorbe 100 J et fournit 75 J utiles. Quel est son rendement ?

**Solution**

1. Quand elle est perpendiculaire au déplacement : $\cos 90° = 0$. À revoir : [Travail et puissance](#travail-et-puissance).
2. Elle est multipliée par 4, car la vitesse est au carré. À revoir : [Exercice 5 — Énergie cinétique](#exercice-5-energie-cinetique).
3. $3{,}6 \times 10^{6}\,J$. À revoir : [Le regard du Système international](#le-regard-du-systeme-international).
4. Elle devient de l'énergie cinétique. À revoir : [Énergies cinétique et potentielle](#energies-cinetique-et-potentielle).
5. $75/100 = 0{,}75$. À revoir : [Exercice 4 — Pivot SI inter-matières : bilan kWh du moteur](#exercice-4-pivot-si-inter-matieres-bilan-kwh-du-moteur).

## L'essentiel

- Énergie en **joules** : $1\,J = 1\,N\cdot m$ ; puissance en **watts** : $1\,W = 1\,J/s$ ; $1\,kWh = 3{,}6\,MJ$.
- **Travail** : $W = F\,d\cos\alpha$ (J) ; **puissance** : $P = W/\Delta t$ (W).
- **Énergie cinétique** : $E_c = \frac{1}{2} m v^2$ ; **potentielle** : $E_{pp} = m\,g\,z$.
- **Conservation** (chute libre) : $E_c + E_{pp} = \text{constante}$ ; $W_{poids} = -\Delta E_{pp} = \Delta E_c$.
- **Rendement** : $\eta = E_{utile}/E_{absorbée} \leq 1$ ; $E = P\,t$ (W×s = J ; kW×h = kWh).
- Conversions avant le calcul : kW→W, h→s, kWh→J (×3,6×10⁶).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Travail d'une force | $W = F d \cos\alpha$ | J | Exemple, ex. 1 |
| Puissance | $P = W/\Delta t$ | W | Exemple |
| Énergie cinétique | $E_c = \frac{1}{2} m v^2$ | J | Ex. 5 |
| Énergie potentielle | $E_{pp} = m g z$ | J | Ex. 2 |
| Conservation en chute | $E_c + E_{pp} = cte$ | J | Exemple, ex. 3 |
| Énergie électrique | $E = P t$ (kWh = kW×h) | J, kWh | Ex. 4 (pivot) |
| Rendement | $\eta = E_u/E_a$ | — | Ex. 4, 7 |

# Ressources et liens

## Sources du cours

- [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf) : travail d'une force, énergie cinétique, énergie potentielle et conservation.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : définitions du joule et du watt.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : place de l'énergie en seconde.

## Vidéos et liens

- [Énergie, conversions, rendement — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)
- [Équations : remonter une formule — 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)
