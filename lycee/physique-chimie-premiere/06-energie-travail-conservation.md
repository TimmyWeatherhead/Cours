---
id: Timmy-PHY-1RE-ETRA-001
titre: Travail d'une force, énergies, conservation et rendement
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, travail d'une force, énergie cinétique, énergie potentielle, conservation de l'énergie, puissance, rendement, kWh]
ordre: 6
resume: Le travail d'une force constante vaut W = F × d × cos α (en joules). L'énergie cinétique vaut Ec = ½mv², l'énergie potentielle de pesanteur Ep = mgh. Dans la chute libre, Ep + Ec se conserve : le travail du poids, W = mgh, est égal à la variation de Ec. La puissance vaut P = E/Δt (watt) et le rendement η = E_utile/E_reçue.
---

> **Fil rouge 2 (énergie : conversions et transferts)** · **Vient de** : [énergie, travail, puissance (2de)](../physique-chimie-seconde/09-energie-travail-puissance.md) · [forces, poids (2de)](../physique-chimie-seconde/08-forces-inertie-gravitation.md) · [mouvement et lois de Newton (1re)](05-mouvement-lois-newton.md) · **Sert à** : [ondes et signaux : énergie transportée (1re)](07-ondes-signaux-spectres.md) · [condensateur RC : énergie stockée (1re)](09-electricite-condensateur-rc.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « L'énergie : conversions et transferts » : énergie cinétique, travail d'une force constante, théorème de l'énergie cinétique, énergie potentielle de pesanteur, énergie mécanique, puissance et rendement d'un convertisseur

**À la fin de ce cours, vous saurez :**

- calculer le travail d'une force, avec ou sans angle (exercices 1 et 3) ;
- calculer le travail du poids (exercice 2) ;
- appliquer le théorème de l'énergie cinétique (exercice 4) ;
- convertir une énergie en kWh (exercice 5) ;
- calculer un rendement et un bilan journalier (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une force qui déplace son point d'application fournit de l'énergie

Quand le convoyeur élève une caisse, le moteur exerce une force qui **déplace** la caisse : on dit que la force **travaille**. Le **travail** d'une force constante $\vec{F}$ entre A et B vaut :

$$W_{AB}(\vec{F}) = F \times AB \times \cos\alpha$$

où $\alpha$ est l'angle entre $\vec{F}$ et le déplacement $\overrightarrow{AB}$. Le travail s'exprime en **joules** (J). Il est moteur s'il est positif (la force aide le mouvement), résistant s'il est négatif (elle s'y oppose), nul si la force est perpendiculaire au déplacement.

![Force F = 300 N faisant un angle α = 30° avec le déplacement horizontal d = 2,0 m d'une caisse : W = 300 × 2,0 × cos 30° = 520 J](img/06-travail-force.svg)

::: facile
Une force qui déplace un objet travaille.
Le travail se mesure en joules.
W = F × d × cos α.
Si la force est perpendiculaire, W = 0.
:::

## Deux formes d'énergie mécanique

- L'**énergie cinétique** (liée au mouvement) : $E_c = \dfrac{1}{2}m v^2$.
- L'**énergie potentielle de pesanteur** (liée à l'altitude) : $E_p = m\,g\,h$ (référence $E_p = 0$ au sol).

::: facile
L'énergie cinétique vient de la vitesse.
L'énergie potentielle vient de la hauteur.
Les deux se mesurent en joules (J).
Leur somme est l'énergie mécanique.
:::

## La conservation de l'énergie mécanique

En chute libre (seul le poids travaille), l'énergie mécanique $E_m = E_c + E_p$ **se conserve** : ce que $E_p$ perd, $E_c$ le gagne. Le **théorème de l'énergie cinétique** le dit autrement :

$$\Delta E_c = W(\vec{P}) = m\,g\,h$$

![Diagramme en barres : au départ Ep = 392 J et Ec = 0 ; au milieu Ep = 196 J et Ec = 196 J ; à l'arrivée Ep = 0 et Ec = 392 J ; la somme vaut 392 J à chaque instant](img/06-bilan-energie.svg)

::: facile
Une caisse tombe : elle perd de la hauteur.
Elle gagne de la vitesse.
Ce que Ep perd, Ec le gagne.
Sans frottement, le total reste le même.
:::

## Puissance et rendement

La **puissance** est l'énergie transférée par unité de temps : $P = E/\Delta t$ (en watts, W). Le **rendement** compare l'énergie utile à l'énergie reçue :

$$\eta = \frac{E_{utile}}{E_{reçue}}$$

L'unité usuelle d'énergie électrique est le **kilowatt-heure** : $1\ \text{kWh} = 3{,}6 \times 10^{6}\ \text{J} = 3{,}6\ \text{MJ}$.

::: facile
La puissance est l'énergie divisée par la durée.
Elle se mesure en watts (W).
Le rendement compare l'énergie utile à l'énergie reçue.
Il est toujours inférieur à 1.
:::

> **À retenir** : $W = F d \cos\alpha$, $E_c = \frac{1}{2}mv^2$, $E_p = mgh$ ; en chute libre $E_c + E_p$ se conserve ; $P = E/\Delta t$ et $\eta = E_{utile}/E_{reçue}$.

# Les formules

## Le travail d'une force constante

$$W_{AB}(\vec{F}) = F \times AB \times \cos\alpha$$

**Ce que cela représente.**

- **Données.** La norme $F$ (N), la longueur du déplacement $AB$ (m), l'angle $\alpha$ entre $\vec{F}$ et $\overrightarrow{AB}$.
- **Résultat.** $W$ en joules (J) : positif si $\alpha < 90°$, nul si $\alpha = 90°$, négatif si $\alpha > 90°$.
- **Interprétation.** Pour $F = 300$ N, $d = 2{,}0$ m et $\alpha = 30°$ : $W = 300 \times 2{,}0 \times \cos 30° = 600 \times 0{,}866 = 520$ J.
- **Unités.** N × m = J ✓.

## Le travail du poids

Pour un déplacement vertical de hauteur $h$ :

$$W(\vec{P}) = m\,g\,h \ \text{(descente)} \qquad W(\vec{P}) = -m\,g\,h \ \text{(montée)}$$

**Ce que cela représente.**

- **Données.** La masse $m$, la variation d'altitude $h$, $g$.
- **Résultat.** Le poids travaille positivement quand l'objet descend (il fournit de l'énergie), négativement quand il monte.
- **Interprétation.** Une caisse de 20 kg qui descend de 2,0 m : $W = 20 \times 9{,}8 \times 2{,}0 = 392$ J.

## Énergie cinétique et théorème de l'énergie cinétique

$$E_c = \frac{1}{2}m v^2 \qquad \Delta E_c = \sum W(\vec{F})$$

**Ce que cela représente.**

- **Données.** La masse $m$ (kg), la vitesse $v$ (m/s), les travaux des forces appliquées.
- **Résultat.** $E_c$ en J ; la variation de $E_c$ entre deux instants égale la somme des travaux.
- **Interprétation.** En chute libre depuis le repos : $\Delta E_c = mgh$, donc $\frac{1}{2}mv^2 = mgh$ et $v = \sqrt{2gh}$ (retrouvé au chapitre 05).

::: demonstration Le théorème de l'énergie cinétique en chute libre
**Données.** Un objet de masse $m$ lâché sans vitesse initiale d'une hauteur $h$ ; seul le poids travaille.

**On cherche.** La vitesse d'arrivée $v$.

**Raisonnement.** Démonstration directe : on applique le théorème de l'énergie cinétique entre le départ et l'arrivée.
**Étape 1, travaux.** Seul le poids travaille : $W(\vec{P}) = mgh$ (descente).

:::: calcul De mgh à la vitesse d'arrivée
- [4] Théorème de l'énergie cinétique : $E_{c,arrivée} - E_{c,départ} = W(\vec{P})$.
- [3] Au départ, $v = 0$, donc $E_{c,départ} = 0$.
- [2] Donc $E_{c,arrivée} = mgh$, soit $\frac{1}{2}mv^2 = mgh$.
- [1] On simplifie par $m$ et on obtient $v = \sqrt{2gh}$.
::::

**Conclusion.** $v = \sqrt{2gh}$ : la vitesse d'arrivée ne dépend que de $h$, pas de $m$ (cohérent avec le chapitre précédent).

**Source.** [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf)
:::

## Puissance et rendement

$$P = \frac{E}{\Delta t} \qquad \eta = \frac{E_{utile}}{E_{reçue}} \qquad 1\ \text{kWh} = 3{,}6 \times 10^{6}\ \text{J}$$

**Ce que cela représente.**

- **Données.** L'énergie transférée $E$ (J) pendant $\Delta t$ (s) ; l'énergie utile et l'énergie reçue.
- **Résultat.** $P$ en W ; $\eta$ sans unité, souvent exprimé en %.
- **Interprétation.** Un moteur qui reçoit 400 J en 4,0 s absorbe $P = 100$ W ; s'il n'en transmet que 294 J à la caisse, $\eta = 294/400 = 73{,}5\ \%$.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $W$ | travail d'une force (J) | 520 J pour déplacer une caisse |
| $E_c$ | énergie cinétique (J) | 392 J à l'arrivée d'une chute de 2 m |
| $E_p$ | énergie potentielle de pesanteur (J) | 392 J en haut |
| $P$ | puissance (W) | 100 W pour le moteur du convoyeur |
| $\eta$ | rendement (sans unité) | 73,5 % |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Unités dérivées utiles ici : le **joule** $1\,\text{J} = 1\,\text{N·m} = 1\,\text{kg·m}^2\text{/s}^2$, le **watt** $1\,\text{W} = 1\,\text{J/s}$, le **pascal** $1\,\text{Pa} = 1\,\text{N/m}^2$ ; le kWh est hors SI : $1\,\text{kWh} = 3{,}6 \times 10^{6}\,\text{J}$.

**Exemple — le convoyeur de 48 W de la cellule de palettisation fonctionne 8 h par jour.** On convertit **avant** de calculer : $8\ \text{h} = 8 \times 3\,600 = 28\,800\,\text{s}$. Calcul : $E = P \times \Delta t = 48 \times 28\,800 = 1\,382\,400\,\text{J} = 1{,}38\,\text{MJ}$. **Vérification** en kWh (unité usuelle du fournisseur) : $E = 0{,}048\,\text{kW} \times 8\,\text{h} = 0{,}384\,\text{kWh}$ et $0{,}384 \times 3{,}6 \times 10^{6} = 1\,382\,400\,\text{J}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $W_{AB}(\vec{F}) = F \times AB \times \cos\alpha$ | $F$ en N, $AB$ en m, $\alpha$ sans unité | $\text{N} \times \text{m} = \text{J}$ ✓ |
| $W(\vec{P}) = \pm m\,g\,h$ | $m$ en kg, $g$ en m/s², $h$ en m | $\text{kg} \times \text{m/s}^2 \times \text{m} = \text{J}$ ✓ |
| $E_c = \frac{1}{2}m v^2$ ; $\Delta E_c = \sum W(\vec{F})$ | $m$ en kg, $v$ en m/s, $W$ en J | $\text{kg} \times (\text{m/s})^2 = \text{kg·m}^2/\text{s}^2 = \text{J}$ ; J = J ✓ |
| $P = E/\Delta t$ | $E$ en J, $\Delta t$ en s | $\text{J}/\text{s} = \text{W}$ ✓ |
| $\eta = E_{utile}/E_{reçue}$ ; $1\,\text{kWh} = 3{,}6 \times 10^{6}\,\text{J}$ | énergies en J | J/J = sans unité ; $\text{kWh} \times 3{,}6 \times 10^6 = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $E = P \times \Delta t$ exige $\Delta t$ en secondes si $P$ est en watts et $E$ en joules. Une durée arrivée en heures ou une énergie en kWh se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : énergie, puissance<br/>P = E/dt"] --> B["1re : travail W = Fd cos a<br/>Ec, Ep, conservation"]
    C["1re ch5 : chute libre<br/>v = sqrt(2gh)"] --> B
    B --> D["ch7 : énergie d'une onde<br/>et d'un signal"]
    B --> E["ch9 : énergie du<br/>condensateur W = 1/2 C u2"]
```

En seconde, vous avez défini l'énergie et la puissance ([cours de 2de](../physique-chimie-seconde/09-energie-travail-puissance.md)). Le chapitre [05](05-mouvement-lois-newton.md) donnait la chute libre cinématiquement ($v = \sqrt{2gh}$) ; ici, on la retrouve par l'énergie : le travail du poids se convertit en énergie cinétique.

Ce cours sert au [chapitre 07](07-ondes-signaux-spectres.md) (une onde transporte de l'énergie sans déplacer de matière) et au [chapitre 09](09-electricite-condensateur-rc.md) (l'énergie stockée dans un condensateur vaut $W = \frac{1}{2}C u^2$).

# Exemple travaillé

**Le convoyeur de la cellule de palettisation élève une caisse de m = 20 kg de h = 1,5 m en Δt = 4,0 s.** Le moteur reçoit une énergie électrique E = 400 J. Calculer le travail utile, la puissance du moteur et le rendement. (On prend g = 9,8 N/kg.)

**Étape 1, le travail utile.** C'est le travail du poids (négatif) que le moteur compense en valeur absolue :

$$W_{utile} = m\,g\,h = 20 \times 9{,}8 \times 1{,}5 = 294\ \text{J}$$

**Étape 2, la puissance du moteur.**

$$P = \frac{E}{\Delta t} = \frac{400}{4{,}0} = 100\ \text{W}$$

**Étape 3, le rendement.**

$$\eta = \frac{W_{utile}}{E} = \frac{294}{400} = 0{,}735 = 73{,}5\ \%$$

**Étape 4, vérification.** Les pertes valent $400 - 294 = 106$ J (frottements, effet Joule), soit 26,5 % : cohérent avec un petit moteur de convoyeur.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, h, g, dt, E = 20.0, 1.5, 9.8, 4.0, 400.0
W = m * g * h
P = E / dt
eta = W / E
print("W utile = m g h =", fr(W, 1), "J  (294 J)")
print("P = E/dt =", fr(P, 1), "W  (100 W)")
print("eta = W/E =", fr(eta * 100, 1), "%  (73,5 %) ;  pertes =",
      fr((1 - eta) * 100, 1), "%")
print("E en kWh =", fr(E / 3.6e6, 6), "kWh  (1 kWh = 3,6 MJ)")
```

![Convoyeur inclinant élevant une caisse de 20 kg sur h = 1,5 m en 4,0 s : travail utile W = mgh = 294 J, puissance P = 100 W, rendement η = 294/400 = 73,5 %](img/06-pivot-convoyeur.svg)

**Sur le schéma.**

- **Interprétation.** Le dessin reprend les mêmes valeurs : caisse de 20 kg, hauteur 1,5 m, 400 J reçus par le moteur en 4,0 s. On en tire W = 294 J, P = 100 W et η = 73,5 %.

# Pièges classiques

> **Piège classique** : oublier le cos α dans W = F d cos α, ou le prendre égal à 1 par défaut. Une force verticale (poids) sur un déplacement horizontal a un travail **nul** (cos 90° = 0). Avec α = 30°, prendre cos α = 1 donne 600 J au lieu de 520 J. **Détection** : dessiner la force et le déplacement, mesurer l'angle, appliquer cos.

> **Piège n°2** : confondre énergie cinétique et vitesse, ou oublier le carré dans Ec = ½mv². Doubler la vitesse quadruple l'énergie cinétique : à 2v, Ec = 4 × ½mv². **Détection** : les unités — ½mv² en kg·m²/s² = J ✓ ; une formule en mv (sans carré) donne des kg·m/s, pas des joules.

> **Piège n°3** : confondre puissance et énergie, ou watt et watt-heure. La puissance P = E/Δt se mesure en watts (J/s) ; l'énergie en joules, ou en kWh pour le compteur (1 kWh = 3,6 MJ). Dire « 100 Wh » pour une puissance est faux : 100 W pendant 1 h = 100 Wh = 0,1 kWh = 360 kJ. **Détection** : P en W = J/s ; E en J ou kWh, jamais « W » pour une énergie.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Travail d'une force dans la direction du mouvement

**Difficulté : 1/5**

Une force de $F = 300$ N déplace une caisse de $d = 2{,}0$ m dans sa propre direction. Calculer le travail W.

**Solution**

Ici $\alpha = 0°$, donc $\cos\alpha = 1$ :

$$W = F \times d \times \cos 0° = 300 \times 2{,}0 \times 1 = 600\ \text{J}$$

::: demonstration
**Données.** $F = 300$ N ; $d = 2{,}0$ m ; $\alpha = 0°$.

**On cherche.** $W$.

**Raisonnement.** Démonstration directe : $W = F d \cos\alpha$.

**Conclusion.** $W = 600$ J. Unités : N × m = J ✓.
:::

```python run
F, d = 300.0, 2.0
print("W = F.d.cos(0) =", F * d, "J  (600 J)")
```

## Exercice 2 — Travail du poids en chute

**Difficulté : 2/5**

Une caisse de $m = 20$ kg tombe de $h = 2{,}0$ m. Calculer le travail du poids. ($g = 9{,}8\ \text{N/kg}$)

**Solution**

Le poids (vertical vers le bas) et le déplacement (vertical vers le bas) sont dans le même sens : $W(\vec{P}) = +mgh$ :

$$W(\vec{P}) = 20 \times 9{,}8 \times 2{,}0 = 392\ \text{J}$$

::: demonstration
**Données.** $m = 20$ kg ; $h = 2{,}0$ m ; $g = 9{,}8$ N/kg.

**On cherche.** $W(\vec{P})$.

**Raisonnement.** Démonstration directe : en descente, $\vec{P}$ et $\overrightarrow{AB}$ même sens, $W = mgh$.

**Conclusion.** $W(\vec{P}) = 392$ J (positif : le poids fournit de l'énergie).
:::

```python run
m, h, g = 20.0, 2.0, 9.8
print("W(poids) = m g h =", m * g * h, "J  (392 J, positif en descente)")
```

## Exercice 3 — Travail avec un angle

**Difficulté : 3/5**

On tire une caisse avec une force $F = 300$ N faisant un angle $\alpha = 30°$ avec l'horizontal, sur $d = 2{,}0$ m. Calculer W. Et si la force était verticale ($\alpha = 90°$) ?

**Solution**

$$W = 300 \times 2{,}0 \times \cos 30° = 600 \times 0{,}866 = 519{,}6 \approx 520\ \text{J}$$

Si $\alpha = 90°$ : $\cos 90° = 0$, donc $W = 0$ J (la force verticale ne travaille pas sur un déplacement horizontal).

::: demonstration
**Données.** $F = 300$ N ; $d = 2{,}0$ m ; $\alpha = 30°$ puis 90°.

**On cherche.** $W$.

**Raisonnement.** Démonstration directe : $W = F d \cos\alpha$.

**Conclusion.** $W = 520$ J pour 30° ; $W = 0$ pour 90°.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

F, d = 300.0, 2.0
for a in (30, 90):
    print("alpha =", a, "deg -> W = F.d.cos a =",
          fr(F * d * math.cos(math.radians(a)), 1), "J")
```

## Exercice 4 — Énergie cinétique et théorème

**Difficulté : 3/5**

La caisse de 20 kg arrive au sol à $v = 6{,}26$ m/s (chute de 2,0 m). Calculer son énergie cinétique, et vérifier le théorème de l'énergie cinétique.

**Solution**

$$E_c = \frac{1}{2}m v^2 = \frac{1}{2} \times 20 \times 6{,}26^2 = 10 \times 39{,}2 = 392\ \text{J}$$

Théorème : $\Delta E_c = W(\vec{P}) = mgh = 392$ J, et $E_c$ passe de 0 à 392 J ✓.

::: demonstration
**Données.** $m = 20$ kg ; $v = 6{,}26$ m/s ; $h = 2{,}0$ m.

**On cherche.** $E_c$ et la vérification.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2}mv^2$ ; théorème de l'énergie cinétique $\Delta E_c = mgh$.

**Conclusion.** $E_c = 392$ J = $mgh$ ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, v, h, g = 20.0, 6.26, 2.0, 9.8
Ec = 0.5 * m * v * v
print("Ec = 1/2 m v2 =", fr(Ec, 1), "J ;  mgh =", fr(m * g * h, 1),
      "J -> egalite verifiee")
```

## Exercice 5 — Puissance et conversion en kWh

**Difficulté : 4/5**

Un moteur fournit une énergie $E = 2{,}0$ kJ en $\Delta t = 5{,}0$ s.

1. Calculer sa puissance $P$.
2. Convertir $E$ en kWh. (Rappel : $1\ \text{kWh} = 3{,}6 \times 10^{6}$ J.)

**Solution**

1. $P = E/\Delta t = 2\,000/5{,}0 = 400$ W.
2. $E = 2\,000\ \text{J} = \dfrac{2\,000}{3{,}6 \times 10^{6}} = 5{,}56 \times 10^{-4}\ \text{kWh}$.

::: demonstration
**Données.** $E = 2{,}0$ kJ = 2 000 J ; $\Delta t = 5{,}0$ s.

**On cherche.** $P$ et $E$ en kWh.

**Raisonnement.** Démonstration directe : $P = E/\Delta t$ ; conversion 1 kWh = 3,6 MJ.

**Conclusion.** $P = 400$ W ; $E = 5{,}56 \times 10^{-4}$ kWh. Unités : J/s = W ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E, dt = 2000.0, 5.0
P = E / dt
print("P = E/dt =", fr(P, 1), "W")
print("E =", fr(E / 3.6e6, 6), "kWh  (5,56x10^-4 kWh)")
```

## Exercice 6 — Rendement d'un moteur

**Difficulté : 4/5**

Le moteur du convoyeur reçoit $E_{reçue} = 400$ J et transmet $E_{utile} = 294$ J à la caisse. Calculer le rendement $\eta$ (en %). Quelles sont les pertes ?

**Solution**

$$\eta = \frac{E_{utile}}{E_{reçue}} = \frac{294}{400} = 0{,}735 = 73{,}5\ \%$$

Pertes : $400 - 294 = 106$ J, soit 26,5 % (frottements, effet Joule dans le moteur).

::: demonstration
**Données.** $E_{reçue} = 400$ J ; $E_{utile} = 294$ J.

**On cherche.** $\eta$ et les pertes.

**Raisonnement.** Démonstration directe : $\eta = E_{utile}/E_{reçue}$ ; pertes = $E_{reçue} - E_{utile}$.

**Conclusion.** $\eta = 73{,}5\ \%$ ; pertes = 106 J (26,5 %).
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E_recue, E_utile = 400.0, 294.0
eta = E_utile / E_recue
print("eta =", fr(eta * 100, 1), "% ;  pertes =", fr(E_recue - E_utile, 0),
      "J =", fr((1 - eta) * 100, 1), "%")
```

## Exercice 7 — Bilan énergétique complet du convoyeur de la cellule (exercice pivot : énergie en atelier)

**Difficulté : 5/5**

Le convoyeur de la cellule de palettisation élève chaque caisse de $m = 20$ kg de $h = 1{,}5$ m en $\Delta t = 4{,}0$ s. Le moteur reçoit $E = 400$ J par caisse. La cellule tourne 8,0 h par jour.

![1. Le convoyeur inclinant élève une caisse de 20 kg de h = 1,5 m. 2. Le moteur (400 J en 4,0 s) : W utile = 294 J, P = 100 W, rendement 73,5 %](img/06-pivot-convoyeur.svg)

**Rappel.** La puissance se calcule par $P = E/\Delta t$ et le rendement par $\eta = E_{utile}/E_{reçue}$ ([énergie, travail et puissance, cours de 2de](../physique-chimie-seconde/09-energie-travail-puissance.md)) ; la chute libre donnait $E_c = mgh$ à l'arrivée ([chapitre 05](05-mouvement-lois-newton.md)). On prend $g = 9{,}8\ \text{N/kg}$.

1. Calculer le travail utile $W$ pour élever une caisse.
2. Calculer la puissance $P$ du moteur et le rendement $\eta$.
3. Le convoyeur traite 120 caisses par heure. Quelle énergie le moteur reçoit-il en 8,0 h ? Exprimer le résultat en kWh.
4. Décision : le contrat d'électricité facture le kWh ; ce poste coûte-t-il cher ? (ordre de grandeur)

**Solution**

1. **Travail utile.**

$$W = m\,g\,h = 20 \times 9{,}8 \times 1{,}5 = 294\ \text{J}$$

2. **Puissance et rendement.**

$$P = \frac{E}{\Delta t} = \frac{400}{4{,}0} = 100\ \text{W} \qquad \eta = \frac{294}{400} = 73{,}5\ \%$$

3. **Énergie journalière.** Caisses par jour : $120 \times 8{,}0 = 960$. Énergie reçue par le moteur :

$$E_{jour} = 960 \times 400 = 384\,000\ \text{J} = \frac{384\,000}{3{,}6 \times 10^{6}} = 0{,}107 \approx 0{,}11\ \text{kWh}$$

4. **Décision.** À environ 0,25 €/kWh, le poste coûte $0{,}11 \times 0{,}25 \approx 0{,}027$ € par jour, soit environ 3 centimes : **négligeable** pour la facture électrique de l'atelier.

::: demonstration
**Données.** $m = 20$ kg ; $h = 1{,}5$ m ; $\Delta t = 4{,}0$ s ; $E = 400$ J/caisse ; cadence 120 caisses/h ; 8,0 h/jour ; $g = 9{,}8$ N/kg.

**On cherche.** $W$, $P$, $\eta$, $E_{jour}$ en kWh, et la décision.

**Raisonnement.** Démonstration directe : $W = mgh$, $P = E/\Delta t$, $\eta = W/E$, $E_{jour} = 960 \times 400$ J puis conversion en kWh.
**Étape 1, travail.** $W = 294$ J.
**Étape 2, puissance et rendement.** $P = 100$ W ; $\eta = 73{,}5\ \%$.
**Étape 3, énergie journalière.** $E_{jour} = 384\,000$ J = 0,107 kWh ≈ 0,11 kWh.
**Étape 4, décision.** ~3 centimes/jour : négligeable.

**Conclusion.** $W = 294$ J ; $P = 100$ W ; $\eta = 73{,}5\ \%$ ; $E_{jour} \approx 0{,}11$ kWh. Unités : J, W, %, kWh ✓.

**Source.** [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf)
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, h, g, dt, E = 20.0, 1.5, 9.8, 4.0, 400.0
W = m * g * h
P = E / dt
eta = W / E
caisses = 120 * 8.0
E_jour = caisses * E
print("W = m g h =", fr(W, 1), "J ;  P =", fr(P, 1), "W ;  eta =",
      fr(eta * 100, 1), "%")
print("caisses/jour =", int(caisses), ";  E_jour =", fr(E_jour, 0), "J =",
      fr(E_jour / 3.6e6, 3), "kWh")
```

**Sur le schéma.**

- **Interprétation.** Les valeurs du panneau (W = 294 J, P = 100 W, η = 73,5 %) sont celles du calcul ; la conversion en kWh donne l'ordre de grandeur de la facture journalière.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une force est perpendiculaire au déplacement. Quel est son travail ?
2. La vitesse double. Que devient l'énergie cinétique ?
3. Quand l'énergie mécanique se conserve-t-elle ?
4. Convertissez 1 kWh en joules.
5. Un moteur reçoit 400 J et en transmet 294. Quel est son rendement ?

**Solution**

1. 0 J, car $\cos 90° = 0$. À revoir : [Une force qui déplace son point d'application fournit de l'énergie](#une-force-qui-deplace-son-point-d-application-fournit-de-l-energie).
2. Elle est multipliée par 4. À revoir : [Pièges classiques](#pieges-classiques).
3. Quand seul le poids travaille, par exemple en chute libre sans frottement. À revoir : [La conservation de l'énergie mécanique](#la-conservation-de-l-energie-mecanique).
4. $1\,000 \times 3\,600 = 3{,}6 \times 10^{6}\,\text{J}$. À revoir : [Puissance et rendement](#puissance-et-rendement).
5. $294/400 = 0{,}735$, soit 73,5 %. À revoir : [Exercice 6 — Rendement d'un moteur](#exercice-6-rendement-d-un-moteur).

## L'essentiel

- Travail d'une force constante :
  - $\boldsymbol{W = F \times d \times \cos\alpha}$ \ (J)
- Travail du poids : $+mgh$ en descente, $-mgh$ en montée.
- Énergies mécaniques :
  - $\boldsymbol{E_c = \dfrac{1}{2}m v^2 \qquad E_p = m\,g\,h}$
- Conservation (chute libre) et théorème de l'énergie cinétique :
  - $\boldsymbol{E_c + E_p = \text{constante} \qquad \Delta E_c = \sum W}$
- Puissance et rendement :
  - $\boldsymbol{P = \dfrac{E}{\Delta t}\ \text{(W)} \qquad \eta = \dfrac{E_{utile}}{E_{reçue}}}$
- Conversion : $1\ \text{kWh} = 3{,}6 \times 10^{6}\ \text{J}$.
- Image mentale : la barre d'énergie qui passe de Ep à Ec pendant la chute, somme constante.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Travail d'une force | $W = F d \cos\alpha$ (J) | Les formules, ex. 1-3 |
| Travail du poids | $W = \pm mgh$ | Exercice 2 |
| Énergie cinétique | $E_c = \frac{1}{2}mv^2$ | Exercice 4 |
| Énergie potentielle | $E_p = mgh$ | Bilan, exemple |
| Vitesse d'arrivée en chute | $v = \sqrt{2gh}$ (par les énergies) | Les formules, ex. 4 |
| Puissance | $P = E/\Delta t$ (W) | Exemple, ex. 5 |
| Rendement | $\eta = E_{utile}/E_{reçue}$ | Exemple, ex. 6 |
| Énergie en kWh | diviser les J par $3{,}6 \times 10^{6}$ | Exercice 5 et 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : travail, énergies, théorème de l'énergie cinétique et rendement.
- [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf) : travail d'une force, énergie et puissance.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Kinetic Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/ke.html) : énergie cinétique.
- [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf) : conservation de l'énergie mécanique.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — travail d'une force, énergie cinétique et conservation, première](https://www.youtube.com/results?search_query=travail+d%27une+force+%C3%A9nergie+cin%C3%A9tique+conservation+premi%C3%A8re)
- [YouTube — puissance, rendement et kilowatt-heure](https://www.youtube.com/results?search_query=puissance+rendement+kWh+%C3%A9lectricit%C3%A9+cours)
- [Énergie, travail, puissance — cours de 2de](../physique-chimie-seconde/09-energie-travail-puissance.md)
