---
id: Timmy-PHY-TLE-TBIL-001
titre: Premier et second principes, bilans énergétiques
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, thermodynamique, premier principe, second principe, entropie, rendement, bilan énergétique, flux thermique, loi de Fourier]
ordre: 10
resume: Pour un système fermé, le premier principe s'écrit ΔU = W + Q : l'énergie interne varie de la somme du travail et de la chaleur reçus. Le second principe introduit l'entropie S (J/K) : ΔS = S_échangée + S_créée avec S_créée ≥ 0, et pour un thermostat à T, S_échangée = Q/T. Un bilan énergétique de la cellule de palettisation (convoyeur 48 W, robot, automate M221) répartit l'énergie électrique consommée en énergie utile et en chaleur perdue.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [énergie, travail, conservation (1re)](../physique-chimie-premiere/06-energie-travail-conservation.md) · [électricité RLC, puissance (chap. 9)](09-electricite-rlc-resonance.md) · [titrages et cinétique (chap. 4)](04-titrages-suivi-cinetique.md) · **Sert à** : [synthèses organiques et chimie verte (chap. 2)](02-syntheses-organiques.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « L'énergie : conversions et transferts » : énergie interne, premier principe de la thermodynamique, capacité thermique, modes de transfert thermique, flux et résistance thermiques, bilan d'énergie

> **Au-delà du programme** · l'entropie et le second principe s'étudient après le bac, comme le travail écrit avec une intégrale. L'exercice 5 et la dernière question de l'exercice 7 peuvent attendre.

**À la fin de ce cours, vous saurez :**

- calculer l'énergie d'un changement d'état (exercice 1) ;
- appliquer le premier principe (exercices 2 et 3) ;
- calculer un rendement et des pertes (exercice 4) ;
- calculer un flux thermique à travers une paroi (exercice 6) ;
- dresser le bilan d'énergie d'une cellule (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le premier principe : l'énergie se conserve, elle change de forme

Pour un **système fermé** (qui n'échange pas de matière avec l'extérieur), l'**énergie interne** $U$ varie selon :

$$\Delta U = W + Q$$

où $W$ est le travail des forces (reçu > 0) et $Q$ la chaleur (chaleur reçue > 0). C'est l'énoncé du **premier principe de la thermodynamique** : l'énergie se conserve globalement, mais change de forme (électrique → mécanique → thermique...).

![1. Premier principe : ΔU = W + Q (W travail reçu, Q chaleur reçue). 2. Second principe : ΔS = S_échangée + S_créée, avec S_créée ≥ 0 ; pour un thermostat à T, S_échangée = Q/T. 3. Bilan d'une cellule de palettisation : énergie électrique reçue → énergie utile (mouvement) + chaleur perdue](img/10-premier-second-principes.svg)

À l'atelier GMP, le moteur du convoyeur de la cellule de palettisation (48 W) reçoit de l'énergie électrique. Une partie sert au mouvement (utile), le reste part en chaleur dans le moteur (pertes). Le premier principe quantifie ce partage.

::: facile
L'énergie se conserve toujours.
Elle change de forme, par exemple électrique en chaleur.
Le premier principe s'écrit ΔU = W + Q.
L'entropie mesure la dégradation de l'énergie.
L'entropie créée n'est jamais négative : c'est le second principe.
:::

## Le second principe et l'entropie : les transformations irréversibles

Toute transformation réelle crée de l'**entropie** : pour un système en contact avec un thermostat à la température $T$ (en kelvin) :

$$\Delta S = \frac{Q}{T} + S_{\text{créée}} \qquad \text{avec} \qquad S_{\text{créée}} \geq 0$$

où $Q$ est la chaleur reçue par le système (J) et $T$ en K. L'entropie $S$ s'exprime en J/K. Une transformation réversible a $S_{\text{créée}} = 0$ ; une transformation réelle (frottements, effet Joule, diffusion) a $S_{\text{créée}} > 0$ : c'est le **second principe**.

::: facile
La chaleur va du chaud vers le froid.
Le trajet inverse demande de l'énergie.
Chaque frottement transforme du travail en chaleur.
L'entropie mesure cette dégradation.
Elle augmente à chaque transformation réelle.
:::

> **À retenir** : premier principe $\Delta U = W + Q$ (conservation de l'énergie) ; second principe $\Delta S = Q/T + S_{\text{créée}}$ avec $S_{\text{créée}} \geq 0$ ; rendement d'une conversion $\eta = E_{\text{utile}}/E_{\text{reçue}} \leq 1$ ; flux thermique $\Phi = \Delta T/R_{th}$ (loi de Fourier).

# Les formules

## Premier principe : ΔU = W + Q

$$\Delta U = W + Q$$

**Ce que cela représente.**

- **Données.** Le travail $W$ reçu par le système (J) et la chaleur $Q$ reçue (J) ; à volume constant, $\Delta U = Q_V$.
- **Résultat.** La variation d'énergie interne $\Delta U$ (J).
- **Interprétation.** Si le système ne reçoit que de la chaleur ($W = 0$), $\Delta U = Q > 0$ : il se réchauffe. La capacité thermique $C$ relie $Q$ et $\Delta T$ : $Q = C\,\Delta T$ (C en J/K) ; pour une masse $m$ d'eau liquide, $c = 4\,180\ \text{J·kg}^{-1}\text{·K}^{-1}$.
- **Unités.** J = J + J ✓.

::: demonstration Le premier principe pour une transformation isochore
**Données.** Un système fermé subissant une transformation à volume constant, recevant une chaleur $Q_V$.

**On cherche.** $\Delta U$.

**Raisonnement.** Démonstration directe : à volume constant, le travail des forces de pression est nul ($W = 0$), donc $\Delta U = Q_V$.
**Étape 1, travail nul.** $W = -\int p\,\mathrm{d}V = 0$ car $\mathrm{d}V = 0$.

:::: calcul De W = 0 à ΔU = Q_V
- [4] Premier principe : $\Delta U = W + Q$.
- [3] Transformation isochore : $\mathrm{d}V = 0$, donc $W = -\int p\,\mathrm{d}V = 0$.
- [2] Il reste $\Delta U = Q_V$.
- [1] $\Delta U = Q_V$ (J).
::::

**Conclusion.** À volume constant, toute la chaleur reçue sert à augmenter l'énergie interne : $\Delta U = Q_V$ (unité : J ✓).

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « First Law of Thermodynamics » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/firlaw.html)
:::

## Changement d'état : Q = m·L

$$Q = m\, L$$

**Ce que cela représente.**

- **Données.** La masse $m$ (kg) qui change d'état, l'**énergie massique de changement d'état** $L$ (J/kg) : $L_{fusion} = 3{,}34 \times 10^{5}\ \text{J/kg}$ pour l'eau, $L_{vaporisation} = 2{,}26 \times 10^{6}\ \text{J/kg}$.
- **Résultat.** La chaleur $Q$ (J) absorbée (fusion, vaporisation) ou cédée (solidification, liquéfaction).
- **Interprétation.** Pendant le changement d'état, la température reste constante : toute l'énergie sert à séparer les molécules les unes des autres.
- **Unités.** kg × J/kg = J ✓.

## Second principe : ΔS = Q/T + S_créée

$$\Delta S = \frac{Q}{T} + S_{\text{créée}} \qquad S_{\text{créée}} \geq 0 \qquad \text{(S en J/K, T en K)}$$

**Ce que cela représente.**

- **Données.** La chaleur $Q$ reçue par le système (J), la température $T$ du thermostat (K).
- **Résultat.** La variation d'entropie $\Delta S$ (J/K) ; le terme $Q/T$ est l'entropie **échangée**, $S_{\text{créée}}$ l'entropie **créée** (toujours ≥ 0).
- **Interprétation.** L'effet Joule dégrade de l'énergie électrique en chaleur : $S_{\text{créée}} > 0$. Le chemin inverse est limité : une machine qui tourne en cycle ne transforme jamais toute la chaleur reçue en travail.
- **Unités.** J/K ✓.

## Rendement d'une conversion : η = E_utile / E_reçue

$$\eta = \frac{E_{\text{utile}}}{E_{\text{reçue}}} = \frac{P_{\text{utile}}}{P_{\text{reçue}}} \qquad 0 \leq \eta \leq 1$$

**Ce que cela représente.**

- **Données.** L'énergie (ou la puissance) reçue par le convertisseur et celle qu'il fournit sous la forme utile.
- **Résultat.** Le rendement $\eta$ (sans unité, souvent en %). Les pertes valent $E_{\text{perdue}} = E_{\text{reçue}} - E_{\text{utile}} = (1 - \eta) E_{\text{reçue}}$.
- **Interprétation.** Un moteur de rendement 75 % transforme 75 % de l'énergie électrique en mouvement ; 25 % chauffe le moteur.
- **Unités.** J/J = sans unité ✓.

## Flux thermique (loi de Fourier) : Φ = ΔT/R_th

$$\Phi = \frac{\Delta T}{R_{th}} \qquad \text{avec} \qquad R_{th} = \frac{e}{\lambda\, S}$$

**Ce que cela représente.**

- **Données.** L'épaisseur $e$ (m) de la paroi, sa surface $S$ (m²), sa conductivité thermique $\lambda$ (W·m⁻¹·K⁻¹), l'écart de température $\Delta T$ (K) entre les deux faces.
- **Résultat.** Le flux thermique $\Phi$ (W) qui traverse la paroi de la face chaude vers la face froide ; la résistance thermique $R_{th}$ (K/W).
- **Interprétation.** Plus la paroi est épaisse ou peu conductrice, plus $R_{th}$ est grande et plus le flux est faible. C'est le principe de l'isolation de l'atelier.
- **Unités.** K/(K/W) = W ✓ ; e/(λS) : m/((W·m⁻¹·K⁻¹)·m²) = K/W ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\Delta U$ | variation d'énergie interne (J) | chauffage d'un bain : ΔU = Q_V |
| $W$, $Q$ | travail, chaleur reçus (J) | compression : W = +200 J ; refroidissement : Q = −150 J |
| $L$ | énergie massique de changement d'état (J/kg) | fusion de glace : 3,34×10⁵ J/kg |
| $S$ | entropie (J/K) | atelier à 293 K recevant 1 MJ : ΔS = 3,4×10³ J/K |
| $S_{\text{créée}}$ | entropie créée (J/K), ≥ 0 | effet Joule : S_créée > 0 |
| $\eta$ | rendement (sans unité) | moteur du convoyeur : η = 0,75 |
| $\Phi$ | flux thermique (W) | paroi de l'atelier : Φ = 40 W |
| $R_{th}$ | résistance thermique (K/W) | mur isolé : R_th = 2,5 K/W |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Les unités dérivées de ce chapitre sont le joule (J = N·m = kg·m²·s⁻²) et le watt (W = J/s). S'y ajoutent le joule par kelvin (J/K, unité d'entropie) et le watt par mètre-kelvin (W·m⁻¹·K⁻¹).

La température thermodynamique se mesure en **kelvin** : $T(\text{K}) = \theta(^{\circ}\text{C}) + 273{,}15$ ; les écarts de température sont les mêmes en K et en °C. Le kilojoule et le mégajoule ne sont pas SI : $1\ \text{kJ} = 10^{3}\ \text{J}$, $1\ \text{MJ} = 10^{6}\ \text{J}$, $1\ \text{kWh} = 3{,}6 \times 10^{6}\ \text{J}$.

**Exemple — le convoyeur 48 W de la cellule de palettisation.** Le convoyeur (robot à ventouses, automate M221) fonctionne 8 h par jour : $\Delta t = 8 \times 3\,600 = 28\,800\ \text{s}$ (conversion h → s avant). Énergie électrique consommée : $E = P \times \Delta t = 48 \times 28\,800 = 1{,}3824 \times 10^{6}\ \text{J} = 1{,}38\ \text{MJ}$ (ou 0,384 kWh).

Avec un rendement moteur $\eta = 0{,}75$ : énergie utile $E_u = 0{,}75 \times 1{,}3824 \times 10^{6} = 1{,}04 \times 10^{6}\ \text{J}$ et pertes (chaleur) $E_{perdue} = 0{,}35 \times 10^{6}\ \text{J}$. **Vérification** : $E_u + E_{perdue} = 1{,}38 \times 10^{6}$ J ✓ (conservation). Si cet atelier est un thermostat à $T = 293$ K (20 °C), l'entropie échangée vaut $\Delta S = Q/T = 3{,}5 \times 10^{5}/293 = 1{,}2 \times 10^{3}\ \text{J/K}$, et l'entropie créée par l'effet Joule est $S_{créée} > 0$.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\Delta U = W + Q$ | $W$, $Q$, $\Delta U$ en J | J = J + J ✓ |
| $Q = C\,\Delta T$ | $C$ en J/K, $\Delta T$ en K | (J/K) × K = J ✓ |
| $Q = mL$ | $m$ en kg, $L$ en J/kg | kg × J/kg = J ✓ |
| $\Delta S = Q/T + S_{créée}$ | $Q$ en J, $T$ en K, $S$ en J/K | J/K ✓ |
| $\eta = E_u/E_r$ | $E$ en J | J/J = sans unité ✓ |
| $E = P\,\Delta t$ | $P$ en W, $\Delta t$ en s | (J/s) × s = J ✓ |
| $\Phi = \Delta T/R_{th}$ ; $R_{th} = e/(\lambda S)$ | $T$ en K, $e$ en m, $S$ en m², $\lambda$ en W·m⁻¹·K⁻¹ | K/(K/W) = W ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $Q/T$, $T$ doit être en kelvin (20 °C = 293 K, convertir **avant**). Dans $E = P\Delta t$, la durée en secondes (8 h = 28 800 s). Une énergie en kWh se convertit en joules (× 3,6×10⁶) avant toute addition.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Énergie mécanique<br/>(chap. 5, 1re)"] --> B["Premier principe<br/>ΔU = W + Q"]
    B --> C["Second principe<br/>ΔS = Q/T + S_créée"]
    D["Puissance électrique<br/>(chap. 9)"] --> E["Bilan de la cellule<br/>η = E_utile/E_reçue"]
    C --> E
    E --> F["Chimie verte, facteur E<br/>(chap. 2)"]
```

Les chapitres [5](05-mouvement-newton-oscillateurs.md) et [9](09-electricite-rlc-resonance.md) ont défini l'énergie mécanique et la puissance électrique ($P = UI\cos\varphi$) ; en première, le [travail et l'énergie](../physique-chimie-premiere/06-energie-travail-conservation.md) ont introduit le travail $W$. Ce chapitre rassemble tout cela dans les deux principes qui gouvernent les transferts d'énergie, puis dresse le bilan de la cellule de palettisation.

Ce cours boucle le fil 2 : les bilans énergétiques complètent les bilans de matière du [chapitre 2](02-syntheses-organiques.md) (chimie verte, facteur E).

# Exemple travaillé

**Bilan énergétique d'une journée de la cellule de palettisation.** La cellule (convoyeur 48 W, robot à ventouses 200 W, automate M221 10 W) fonctionne 8 h.

Le moteur du convoyeur a un rendement η = 0,75. Calculer l'énergie électrique totale consommée, l'énergie utile du convoyeur, les pertes par effet Joule, et l'entropie reçue par l'atelier supposé à 20 °C.

![1. Bilan de la cellule de palettisation sur 8 h : E_reçue = (48 + 200 + 10) × 28 800 s = 7,43 MJ (énergie électrique). 2. Le convoyeur : E_utile = 0,75 × 1,38 MJ = 1,04 MJ, pertes = 0,35 MJ ; le robot et l'automate chauffent aussi. 3. Atelier à 293 K : l'entropie créée S_créée > 0 ; l'entropie échangée avec le thermostat vaut Q/T ≈ 2,54×10⁴ J/K si toute l'énergie finit en chaleur](img/10-exemple-bilan.svg)

**Étape 1, durée en secondes.** $\Delta t = 8 \times 3\,600 = 28\,800\ \text{s}$.

**Étape 2, énergie électrique totale.** $P_{tot} = 48 + 200 + 10 = 258\ \text{W}$ :

$$E_{reçue} = P_{tot} \times \Delta t = 258 \times 28\,800 = 7{,}430 \times 10^{6}\ \text{J} = 7{,}43\ \text{MJ}$$

**Étape 3, énergie utile du convoyeur et pertes.** $E_{convoyeur} = 48 \times 28\,800 = 1{,}3824 \times 10^{6}\ \text{J}$ ;

$$E_{utile} = \eta \, E_{convoyeur} = 0{,}75 \times 1{,}3824 \times 10^{6} = 1{,}037 \times 10^{6}\ \text{J} \approx 1{,}04\ \text{MJ}$$

$$E_{perdue} = (1 - \eta) E_{convoyeur} = 0{,}25 \times 1{,}3824 \times 10^{6} = 3{,}46 \times 10^{5}\ \text{J} \approx 0{,}35\ \text{MJ}$$

**Étape 4, entropie.** Toute l'énergie finit en chaleur dans l'atelier (premier principe) : $Q = E_{reçue} = 7{,}43 \times 10^{6}\ \text{J}$. L'atelier, thermostat à $T = 20 + 273{,}15 = 293\ \text{K}$ :

$$\Delta S = \frac{Q}{T} = \frac{7{,}43 \times 10^{6}}{293} = 2{,}54 \times 10^{4}\ \text{J/K}$$

avec $S_{créée} > 0$ (transformations réelles : effet Joule, frottements) ✓.

**Étape 5, vérifier.** $E_{utile} + E_{perdue} = 1{,}04 + 0{,}35 = 1{,}39$ MJ ≈ $E_{convoyeur}$ ✓ (aux arrondis près).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

dt = 8 * 3600                      # s
P_convoyeur, P_robot, P_auto = 48.0, 200.0, 10.0
eta = 0.75
E_recue = (P_convoyeur + P_robot + P_auto) * dt
E_conv = P_convoyeur * dt
E_utile = eta * E_conv
E_perdue = (1 - eta) * E_conv
T = 20 + 273.15
print("E_recue =", format(E_recue / 1e6, ".2f").replace(".", ","), "MJ")
print("convoyeur : E_utile =", format(E_utile / 1e6, ".3f").replace(".", ","),
      "MJ ;  pertes =", format(E_perdue / 1e6, ".3f").replace(".", ","), "MJ")
print("verif : utile + perdue =",
      format((E_utile + E_perdue) / 1e6, ".4f").replace(".", ","),
      "= E_convoyeur =", format(E_conv / 1e6, ".4f").replace(".", ","), "MJ")
print("entropie atelier : Delta S = Q/T =",
      format(E_recue / T, ".0f").replace(".", ","), "J/K, avec S_creee > 0")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 donne l'énergie reçue (7,43 MJ) ; le panneau 2 la répartit pour le convoyeur : 1,04 MJ utiles, 0,35 MJ perdus en chaleur. Le panneau 3 rappelle que cette chaleur, à 293 K, correspond à une entropie échangée de 2,54×10⁴ J/K, avec une entropie créée positive.

# Pièges classiques

> **Piège classique** : oublier de convertir la température en kelvin dans $Q/T$. Avec $T = 20$ (au lieu de 293 K), on trouverait $\Delta S = 7{,}43 \times 10^{6}/20 = 3{,}7 \times 10^{5}\ \text{J/K}$, près de 15 fois trop grand. **Détection** : $T(\text{K}) = \theta(^{\circ}\text{C}) + 273{,}15$ avant le calcul.

> **Piège n°2** : confondre chaleur $Q$ et variation d'énergie interne $\Delta U$. Elles ne sont égales qu'à volume constant ($W = 0$). En compression, $W > 0$ : $\Delta U = W + Q > Q$. **Détection** : écrire d'abord $\Delta U = W + Q$, puis regarder si $W = 0$.

> **Piège n°3** : croire qu'un rendement peut dépasser 1, ou confondre énergie reçue et énergie utile. $\eta = E_{utile}/E_{reçue} \leq 1$ toujours (conservation de l'énergie) : avec $\eta = 0{,}75$, les pertes valent $(1 - \eta)E_{reçue} = 0{,}25\,E_{reçue}$, jamais plus que l'énergie reçue. **Détection** : $E_{utile} + E_{perdue} = E_{reçue}$ doit se vérifier à chaque bilan.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fusion de glace

**Difficulté : 1/5**

Quelle chaleur faut-il fournir pour fondre $m = 0{,}50\ \text{kg}$ de glace à 0 °C ? ($L_{fusion} = 3{,}34 \times 10^{5}\ \text{J/kg}$.)

**Solution**

$$Q = m\, L_{fusion} = 0{,}50 \times 3{,}34 \times 10^{5} = 1{,}67 \times 10^{5}\ \text{J} = 167\ \text{kJ}$$

::: demonstration
**Données.** $m = 0{,}50$ kg ; $L_f = 3{,}34 \times 10^{5}$ J/kg.

**On cherche.** $Q$.

**Raisonnement.** Démonstration directe : $Q = mL$ (changement d'état à température constante).

**Conclusion.** $Q = 1{,}67 \times 10^{5}$ J = 167 kJ. Unités : kg × J/kg = J ✓.
:::

```python run
m, Lf = 0.50, 3.34e5
print("Q = m.L =", format(m * Lf / 1000, ".0f").replace(".", ","), "kJ")
```

## Exercice 2 — Premier principe sur une compression

**Difficulté : 2/5**

Un gaz reçoit un travail $W = +200\ \text{J}$ (compression) et cède une chaleur $Q = -150\ \text{J}$ au milieu extérieur. Calculer $\Delta U$. Le gaz se réchauffe-t-il ?

**Solution**

$$\Delta U = W + Q = 200 + (-150) = +50\ \text{J}$$

$\Delta U > 0$ : l'énergie interne augmente, le gaz se réchauffe ✓.

::: demonstration
**Données.** $W = +200$ J (reçu) ; $Q = -150$ J (cédé).

**On cherche.** $\Delta U$.

**Raisonnement.** Démonstration directe : premier principe $\Delta U = W + Q$, avec les signes algébriques.

**Conclusion.** $\Delta U = +50$ J. Unité : J ✓.
:::

```python run
W, Q = 200.0, -150.0
print("Delta U = W + Q =", W + Q, "J (> 0 : le gaz se rechauffe)")
```

## Exercice 3 — Capacité thermique d'un bain

**Difficulté : 3/5**

Un bain de 2,0 L d'eau ($\rho = 1{,}0\ \text{kg/L}$, $c = 4\,180\ \text{J·kg}^{-1}\text{·K}^{-1}$) passe de 20 °C à 35 °C. Calculer la chaleur reçue $Q$. La cellule de palettisation a un tel bain de rinçage : que devient cette énergie si le bain est vidangé sans récupération ?

**Solution**

$m = \rho V = 1{,}0 \times 2{,}0 = 2{,}0\ \text{kg}$ ; $\Delta T = 35 - 20 = 15$ K (les écarts de température sont les mêmes en K et en °C).

$$Q = m\, c\, \Delta T = 2{,}0 \times 4\,180 \times 15 = 1{,}254 \times 10^{5}\ \text{J} \approx 1{,}25 \times 10^{5}\ \text{J} = 125\ \text{kJ}$$

Si le bain est vidangé, ces 125 kJ partent à l'égout avec l'eau tiède : d'où l'intérêt de la récupération.

::: demonstration
**Données.** $V = 2{,}0$ L ; $\rho = 1{,}0$ kg/L ; $c = 4\,180$ J·kg⁻¹·K⁻¹ ; $\Delta T = 15$ K.

**On cherche.** $Q$.

**Raisonnement.** Démonstration directe : $m = \rho V$, puis $Q = mc\Delta T$ (à pression constante, cette chaleur vaut la variation d'enthalpie).

**Conclusion.** $Q = 1{,}25 \times 10^{5}$ J = 125 kJ. Unités : kg × J·kg⁻¹·K⁻¹ × K = J ✓.
:::

```python run
rho, V, c = 1.0, 2.0, 4180.0
m = rho * V
Q = m * c * 15
print("m =", m, "kg ;  Q = m.c.dT =",
      format(Q / 1000, ".1f").replace(".", ","), "kJ")
```

## Exercice 4 — Rendement d'un moteur

**Difficulté : 3/5**

Le moteur du convoyeur de la cellule de palettisation reçoit $E_r = 1{,}38\ \text{MJ}$ d'énergie électrique par journée et fournit $E_u = 1{,}04\ \text{MJ}$ d'énergie mécanique. Calculer le rendement $\eta$ et les pertes. Convertir en kWh.

**Solution**

$$\eta = \frac{E_u}{E_r} = \frac{1{,}04 \times 10^{6}}{1{,}38 \times 10^{6}} = 0{,}75 = 75\ \%$$

Pertes : $E_{perdue} = (1 - 0{,}75) \times 1{,}38 \times 10^{6} = 3{,}5 \times 10^{5}\ \text{J} = 0{,}35\ \text{MJ}$.

En kWh : $E_r = 1{,}38 \times 10^{6}/3{,}6 \times 10^{6} = 0{,}384\ \text{kWh}$ (conversion après, ou avant : même résultat).

::: demonstration
**Données.** $E_r = 1{,}38 \times 10^{6}$ J ; $E_u = 1{,}04 \times 10^{6}$ J.

**On cherche.** $\eta$ et $E_{perdue}$.

**Raisonnement.** Démonstration directe : $\eta = E_u/E_r$, pertes $= E_r - E_u$, conversion MJ → kWh (÷ 3,6).

**Conclusion.** $\eta = 0{,}75$ (75 %) ; pertes = 0,35 MJ = 0,097 kWh. Unités : sans unité, J, kWh ✓.
:::

```python run
Er, Eu = 1.38e6, 1.04e6
eta = Eu / Er
print("eta =", format(eta * 100, ".0f").replace(".", ","), "% ;  pertes =",
      format((1 - eta) * Er / 1e6, ".2f").replace(".", ","), "MJ =",
      format((1 - eta) * Er / 3.6e6, ".3f").replace(".", ","), "kWh")
```

## Exercice 5 — Entropie d'un thermostat

**Difficulté : 4/5**

Un radiateur de l'atelier de la cellule de palettisation cède $Q = -1{,}0 \times 10^{6}\ \text{J}$ à l'air de l'atelier maintenu à $T = 293\ \text{K}$ (20 °C). Calculer la variation d'entropie de l'atelier. Pourquoi a-t-on $S_{créée} > 0$ dans la transformation réelle ?

**Solution**

L'atelier reçoit $Q_{atelier} = +1{,}0 \times 10^{6}\ \text{J}$ (la chaleur cédée par le radiateur est reçue par l'atelier) :

$$\Delta S = \frac{Q}{T} = \frac{1{,}0 \times 10^{6}}{293} = 3{,}41 \times 10^{3}\ \text{J/K}$$

La transformation réelle (transfert thermique spontané du radiateur chaud vers l'atelier plus froid) est irréversible : $S_{créée} > 0$, donc $\Delta S_{univers} = \Delta S_{atelier} + \Delta S_{radiateur} > 0$ ✓.

::: demonstration
**Données.** $Q_{atelier} = +10^{6}$ J ; $T = 293$ K.

**On cherche.** $\Delta S$.

**Raisonnement.** Démonstration directe : thermostat à T, $\Delta S = Q/T$ ; irréversibilité → $S_{créée} > 0$.

**Conclusion.** $\Delta S = 3{,}41 \times 10^{3}$ J/K. Unité : J/K ✓ (T en kelvin, converti avant).
:::

```python run
Q, T = 1.0e6, 20 + 273.15
print("T =", T, "K ;  Delta S = Q/T =", format(Q / T, ".0f").replace(".", ","),
      "J/K")
```

## Exercice 6 — Flux thermique à travers un mur (loi de Fourier)

**Difficulté : 4/5**

Le mur de l'atelier de la cellule de palettisation a une épaisseur $e = 20\ \text{cm}$, une surface $S = 15\ \text{m}^2$, une conductivité $\lambda = 0{,}040\ \text{W·m}^{-1}\text{·K}^{-1}$ (panneau isolant en laine minérale). L'intérieur est à 20 °C, l'extérieur à 5 °C. Calculer la résistance thermique $R_{th}$ et le flux $\Phi$ perdu. Quelle énergie est perdue en 8 h ?

**Solution**

$e = 0{,}20\ \text{m}$ (conversion cm → m avant) ; $\Delta T = 15$ K.

$$R_{th} = \frac{e}{\lambda S} = \frac{0{,}20}{0{,}040 \times 15} = \frac{0{,}20}{0{,}60} = 0{,}333\ \text{K/W}$$

$$\Phi = \frac{\Delta T}{R_{th}} = \frac{15}{0{,}333} = 45\ \text{W}$$

Énergie perdue en 8 h : $E = \Phi \times \Delta t = 45 \times 28\,800 = 1{,}296 \times 10^{6}\ \text{J} \approx 1{,}3\ \text{MJ}$.

::: demonstration
**Données.** $e = 0{,}20$ m ; $S = 15$ m² ; $\lambda = 0{,}040$ W·m⁻¹·K⁻¹ ; $\Delta T = 15$ K ; $\Delta t = 28\,800$ s.

**On cherche.** $R_{th}$, $\Phi$, $E$.

**Raisonnement.** Démonstration directe : loi de Fourier $R_{th} = e/(\lambda S)$, $\Phi = \Delta T/R_{th}$, $E = \Phi \Delta t$ ; conversion cm → m avant.

**Conclusion.** $R_{th} = 0{,}333$ K/W ; $\Phi = 45$ W ; $E = 1{,}3 \times 10^{6}$ J en 8 h. Unités : K/W, W, J ✓.
:::

```python run
e, S, lam = 0.20, 15.0, 0.040
Rth = e / (lam * S)
Phi = 15 / Rth
E = Phi * 8 * 3600
print("R_th =", format(Rth, ".3f").replace(".", ","), "K/W ;  Phi =",
      format(Phi, ".0f").replace(".", ","), "W")
print("E perdue en 8 h =", format(E / 1e6, ".2f").replace(".", ","), "MJ")
```

## Exercice 7 — Bilan énergétique complet de la cellule de palettisation sur 8 h (exercice pivot : thermodynamique en atelier)

**Difficulté : 5/5**

La cellule de palettisation fonctionne 8 h. Le convoyeur prend 48 W (rendement 0,75), le robot à ventouses 200 W (rendement 0,60) et l'automate M221 10 W (consommé intégralement en chaleur). L'atelier est maintenu à 20 °C.

![1. La cellule de palettisation sur 8 h : convoyeur 48 W, robot 200 W, automate M221 10 W. 2. Le bilan : E_reçue = 258 W × 28 800 s = 7,43 MJ ; utiles : 1,04 MJ (convoyeur) + 3,46 MJ (robot) = 4,49 MJ ; pertes en chaleur : 2,94 MJ ; rendement global η = 60,5 % ; entropie échangée avec l'atelier à 293 K : ΔS ≈ 2,5×10⁴ J/K, S_créée > 0 ; décision : 60,5 % est inférieur à 70 %, la cellule n'est pas conforme ; les pertes (2,94 MJ) pourraient chauffer un local voisin](img/10-pivot-bilan.svg)

**Rappel.** La puissance électrique en régime sinusoïdal $P = UI\cos\varphi$ a été vue au [chapitre 9](09-electricite-rlc-resonance.md) ; l'énergie mécanique au [chapitre 5](05-mouvement-newton-oscillateurs.md) ; le premier principe dans ce chapitre.

1. Calculer l'énergie électrique totale $E_{reçue}$ en joules et en kWh.
2. Calculer l'énergie utile totale et les pertes (chaleur) ; en déduire le rendement global $\eta$.
3. Calculer l'entropie échangée avec l'atelier ($T = 293\ \text{K}$) si toute l'énergie finit en chaleur ; que dire de $S_{créée}$ ?
4. Décision : le cahier des charges exige $\eta \geq 0{,}70$. La cellule est-elle conforme ? Quelle énergie perdue pourrait-on récupérer ?

**Solution**

1. $\Delta t = 28\,800\ \text{s}$ ; $P_{tot} = 258\ \text{W}$ :

$$E_{reçue} = 258 \times 28\,800 = 7{,}430 \times 10^{6}\ \text{J} = 7{,}43\ \text{MJ} = \frac{7{,}43 \times 10^{6}}{3{,}6 \times 10^{6}} = 2{,}06\ \text{kWh}$$

2. Énergies utiles : convoyeur $0{,}75 \times 48 \times 28\,800 = 1{,}037 \times 10^{6}$ J ; robot $0{,}60 \times 200 \times 28\,800 = 3{,}456 \times 10^{6}$ J ; automate : 0 (tout part en chaleur). Total utile :

$$E_u = 1{,}037 \times 10^{6} + 3{,}456 \times 10^{6} = 4{,}493 \times 10^{6}\ \text{J} \approx 4{,}49\ \text{MJ}$$

Pertes (chaleur) : pertes du convoyeur $0{,}25 \times 1{,}3824 \times 10^{6} = 3{,}46 \times 10^{5}$ J, du robot $0{,}40 \times 5{,}76 \times 10^{6} = 2{,}304 \times 10^{6}$ J, de l'automate $10 \times 28\,800 = 2{,}88 \times 10^{5}$ J, soit :

$$E_{perdue} = 3{,}46 \times 10^{5} + 2{,}304 \times 10^{6} + 2{,}88 \times 10^{5} = 2{,}938 \times 10^{6}\ \text{J} \approx 2{,}94\ \text{MJ}$$

Rendement global :

$$\eta = \frac{E_u}{E_{reçue}} = \frac{4{,}493 \times 10^{6}}{7{,}430 \times 10^{6}} = 0{,}605 = 60{,}5\ \%$$

Vérification : $E_u + E_{perdue} = 4{,}493 + 2{,}938 = 7{,}431 \times 10^{6}$ J $= E_{reçue}$ ✓ (conservation de l'énergie).
3. $\Delta S = Q/T = 7{,}430 \times 10^{6}/293 = 2{,}54 \times 10^{4}\ \text{J/K}$ ; transformations réelles (effet Joule, frottements) → $S_{créée} > 0$ ✓.

4. **Décision.** $\eta = 0{,}605 < 0{,}70$ : **la cellule n'est pas conforme** au cahier des charges. Les pertes (2,94 MJ/jour) partent en chaleur dans l'atelier. On peut récupérer cette chaleur pour chauffer un local voisin (récupération d'énergie), ce qui valorise les pertes, ou remplacer le robot par un modèle plus efficient.

::: demonstration
**Données.** $P_{conv} = 48$ W (η₁ = 0,75), $P_{robot} = 200$ W (η₂ = 0,60), $P_{auto} = 10$ W ; $\Delta t = 28\,800$ s ; $T = 293$ K ; cahier η ≥ 0,70.

**On cherche.** $E_{reçue}$, $E_u$, $E_{perdue}$, $\eta$, $\Delta S$, conformité.

**Raisonnement.** Démonstration directe : $E = P\Delta t$, $E_u = \sum \eta_i P_i \Delta t$, $\eta = E_u/E_r$, $\Delta S = E_r/T$, comparaison au cahier.
**Étape 1, énergies.** $E_r = 7{,}43 \times 10^{6}$ J = 2,06 kWh ; $E_u = 4{,}49 \times 10^{6}$ J ; pertes 2,94 MJ.
**Étape 2, rendement.** $\eta = 4{,}493/7{,}430 = 0{,}605$.
**Étape 3, entropie.** $\Delta S = 2{,}54 \times 10^{4}$ J/K, $S_{créée} > 0$.

**Conclusion.** $\eta = 60{,}5\ \% < 70\ \%$ : non conforme ; récupérer les 2,94 MJ de pertes. Unités : J, kWh, J/K ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « First Law of Thermodynamics » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/firlaw.html)
:::

```python run
dt = 8 * 3600
P_conv, eta_conv = 48.0, 0.75
P_robot, eta_robot = 200.0, 0.60
P_auto = 10.0
E_r = (P_conv + P_robot + P_auto) * dt
E_u = (eta_conv * P_conv + eta_robot * P_robot) * dt
E_perdue = E_r - E_u
eta = E_u / E_r
T = 293.0
print("E_recue =", format(E_r / 1e6, ".2f").replace(".", ","), "MJ =",
      format(E_r / 3.6e6, ".2f").replace(".", ","), "kWh")
print("E_utile =", format(E_u / 1e6, ".2f").replace(".", ","),
      "MJ ;  pertes =", format(E_perdue / 1e6, ".2f").replace(".", ","), "MJ")
print("eta =", format(eta * 100, ".1f").replace(".", ","), "%  (>= 70 % ?",
      eta >= 0.70, ")")
print("Delta S = E/T =", format(E_r / T, ".0f").replace(".", ","),
      "J/K ;  S_creee > 0")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 rappelle les puissances. Le panneau 2 donne le bilan : $E_{reçue} = 7{,}43$ MJ (2,06 kWh), $E_{utile} = 4{,}49$ MJ, pertes 2,94 MJ, d'où $\eta = 60{,}5\ \% < 70\ \%$ : non conforme, avec récupération possible des pertes en chaleur.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que dit le premier principe ?
2. Un moteur reçoit 100 J et fournit 75 J utiles. Où sont passés les 25 J ?
3. Quelle énergie chauffe 1 kg d'eau de 10 °C ?
4. L'épaisseur d'un isolant double. Que devient le flux thermique ?
5. Un rendement peut-il dépasser 1 ?

**Solution**

1. $\Delta U = W + Q$ : l'énergie interne varie du travail et de la chaleur reçus. À revoir : [Premier principe : ΔU = W + Q](#premier-principe-u-w-q).
2. En chaleur. L'énergie totale est conservée. À revoir : [Rendement d'une conversion : η = E_utile / E_reçue](#rendement-d-une-conversion-e-utile-e-recue).
3. $1 \times 4\,180 \times 10 = 41\,800\,\text{J}$. À revoir : [Exercice 3 — Capacité thermique d'un bain](#exercice-3-capacite-thermique-d-un-bain).
4. Il est divisé par 2. À revoir : [Flux thermique (loi de Fourier) : Φ = ΔT/R_th](#flux-thermique-loi-de-fourier-t-r-th).
5. Non. On ne récupère jamais plus d'énergie que l'on n'en fournit. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Premier principe (système fermé) :
  - $\boldsymbol{\Delta U = W + Q}$ (J ; à volume constant, $\Delta U = Q_V$)
- Changement d'état :
  - $\boldsymbol{Q = m\,L}$ (L en J/kg)
- Second principe et entropie (thermostat à $T$ en K) :
  - $\boldsymbol{\Delta S = \dfrac{Q}{T} + S_{\text{créée}} \qquad S_{\text{créée}} \geq 0}$ (S en J/K)
- Rendement d'une conversion :
  - $\boldsymbol{\eta = \dfrac{E_{\text{utile}}}{E_{\text{reçue}}} \leq 1}$ (pertes $= (1-\eta)E_{reçue}$)
- Flux thermique (loi de Fourier) :
  - $\boldsymbol{\Phi = \dfrac{\Delta T}{R_{th}} \qquad R_{th} = \dfrac{e}{\lambda S}}$ (Φ en W, R_th en K/W)
- Image mentale : l'énergie se conserve (premier principe) mais se dégrade en chaleur (second principe) ; un bilan répartit toujours l'énergie reçue entre utile et perdue.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Variation d'énergie interne | $\Delta U = W + Q$ | Exercice 2 |
| Chaleur d'un changement d'état | $Q = mL$ | Exercice 1 |
| Chaleur sensible | $Q = mc\Delta T$ (eau : c = 4 180 J·kg⁻¹·K⁻¹) | Exercice 3 |
| Rendement d'un convertisseur | $\eta = E_u/E_r \leq 1$ | Exercice 4, exercice 7 |
| Entropie d'un thermostat | $\Delta S = Q/T$ (T en K !) | Exercice 5, exercice 7 |
| Flux thermique à travers une paroi | $\Phi = \Delta T/R_{th}$, $R_{th} = e/(\lambda S)$ | Exercice 6 |
| Conversions SI | 20 °C = 293 K ; 8 h = 28 800 s ; 1 kWh = 3,6×10⁶ J | Le regard du SI |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : énergie interne, premier principe, transferts thermiques et résistance thermique.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « First Law of Thermodynamics » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/firlaw.html) : premier principe de la thermodynamique.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Heat Transfer » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/heatra.html) : conduction, convection et rayonnement.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Specific Heat » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/spht.html) : capacités thermiques massiques.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — ScienceClic (Alessandro Roussel) : premier et second principes de la thermodynamique](https://www.youtube.com/results?search_query=premier+second+principe+thermodynamique+ScienceClic)
- [YouTube — premier principe ΔU = W + Q, terminale](https://www.youtube.com/results?search_query=premier+principe+thermodynamique+W+Q+terminale)
- [YouTube — entropie, second principe, J/K, terminale](https://www.youtube.com/results?search_query=entropie+second+principe+J+K+terminale+physique)
- [YouTube — rendement, bilan énergétique, loi de Fourier, terminale](https://www.youtube.com/results?search_query=rendement+bilan+energetique+loi+de+Fourier+terminale)
