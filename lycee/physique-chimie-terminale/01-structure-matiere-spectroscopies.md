---
id: Timmy-PHY-TLE-SMAT-001
titre: Structure de la matière : spectroscopies UV-visible, IR et RMN
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, spectroscopie, UV-visible, infrarouge, RMN, Beer-Lambert, structure de la matière]
ordre: 1
resume: Toute molécule interagit avec la lumière à des longueurs d'onde qui lui sont propres. Les spectroscopies UV-visible (loi de Beer-Lambert A = ε·l·c), infrarouge (vibrations des liaisons) et RMN du proton (déplacement chimique, règle des n+1) permettent d'identifier une espèce et de la doser, par exemple pour contrôler un bain de traitement de surface en atelier.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [structure électronique et liaisons de Lewis (2de)](../physique-chimie-seconde/06-structure-electronique-lewis.md) · [quantité de matière et solutions (1re)](../physique-chimie-premiere/01-quantite-matiere-solutions-avancees.md) · **Sert à** : [synthèses organiques et chimie verte](02-syntheses-organiques.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Constitution et transformations de la matière » : analyser un système par des méthodes physiques, absorbance, loi de Beer-Lambert, spectroscopies infrarouge et UV-visible

> **Au-delà du programme** · la spectroscopie RMN du proton n'est plus au programme de terminale générale depuis 2019. Elle s'étudie après le bac : la partie qui en parle peut être sautée. L'exercice 5 aussi.

**À la fin de ce cours, vous saurez :**

- calculer une absorbance, une transmittance et une concentration (exercices 1 et 2) ;
- doser un bain trop concentré après dilution (exercice 3) ;
- reconnaître une liaison sur un spectre infrarouge (exercice 4) ;
- convertir longueurs d'onde et nombres d'onde (exercice 6) ;
- décider si un bain est conforme (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois lumières pour lire une molécule

Une molécule possède des niveaux d'énergie quantifiés : elle n'absorbe que certaines longueurs d'onde. En envoyant de la lumière blanche à travers un échantillon et en mesurant ce qui ressort, on obtient un **spectre d'absorption**, sorte d'empreinte de la molécule. Trois domaines servent couramment en chimie organique :

- l'**ultraviolet-visible (UV-visible)**, 200 à 800 nm : il sonde les électrons des liaisons multiples (chromophores) ;
- l'**infrarouge (IR)**, 2,5 à 25 µm : il sonde les **vibrations** des liaisons (élongation, déformation) ;
- la **résonance magnétique nucléaire (RMN)**, en radiofréquences : elle sonde les noyaux d'hydrogène ¹H placés dans un champ magnétique, et renseigne sur leur **voisinage** dans la molécule.

![1. Spectre UV-visible : pic d'absorption à λmax = 810 nm pour les ions cuivre Cu²⁺ en solution aqueuse. 2. Spectre IR : bandes d'absorption caractéristiques, par exemple C=O vers 1710 cm⁻¹ et O-H vers 3300 cm⁻¹. 3. Spectre RMN du proton : pics à déplacement chimique δ, avec intégration et multiplicité](img/01-spectroscopies-panorama.svg)

À l'atelier GMP, ces trois spectroscopies servent au contrôle qualité. L'UV-visible dose un bain de traitement de surface. L'IR vérifie l'absence d'eau dans un solvant. La RMN identifie un solvant organique récupéré.

::: facile
Une molécule absorbe seulement certaines couleurs.
Le spectre ultraviolet-visible (UV) sert à doser une solution colorée.
Le spectre infrarouge (IR) montre les liaisons de la molécule.
La résonance magnétique nucléaire (RMN) montre les atomes d'hydrogène.
Chaque spectre est une empreinte de la molécule.
:::

## Pourquoi la matière absorbe-t-elle à des longueurs d'onde précises ?

L'énergie d'un photon vaut $E = h\nu = \dfrac{hc}{\lambda}$ (voir le [chapitre 08 sur le quantique](08-ondes-em-quantique.md)). Une molécule ne peut absorber que si l'énergie du photon correspond à l'écart entre deux de ses niveaux d'énergie. C'est cette **quantification** qui donne des raies (RMN) ou des bandes (IR, UV-visible) nettes, et non un spectre continu.

::: facile
Une molécule absorbe seulement certaines lumières.
Chaque lumière agit à sa façon.
L'infrarouge fait vibrer les liaisons.
L'ultraviolet et le visible déplacent des électrons.
La liste des lumières absorbées identifie la molécule.
:::

> **À retenir** : une espèce chimique est caractérisée par son spectre (UV-visible, IR, RMN) ; la spectroscopie UV-visible permet en plus de la doser grâce à la loi de Beer-Lambert $A = \varepsilon\, l\, c$.

# Les formules

## Loi de Beer-Lambert : A = ε·l·c

Quand un faisceau de lumière monochromatique d'intensité $I_0$ traverse une cuve d'épaisseur $l$ contenant une solution de concentration $c$, l'intensité émergente $I$ est atténuée. L'**absorbance** $A$ (sans unité) mesure cette atténuation :

$$A = \log_{10}\!\left(\frac{I_0}{I}\right) = -\log_{10}(T)$$

avec $T = I/I_0$ la **transmittance**. La loi de Beer-Lambert relie l'absorbance aux caractéristiques de la solution :

$$A = \varepsilon \, l \, c$$

**Ce que cela représente.**

- **Données.** Une longueur d'onde de travail (souvent $\lambda_{max}$), une cuve d'épaisseur $l$ (en cm en pratique), une concentration $c$ (en mol/L).
- **Résultat.** $A = \varepsilon\, l\, c$, sans unité ; $\varepsilon$ est le **coefficient d'absorption molaire** (en L·mol⁻¹·cm⁻¹), propre à l'espèce à cette longueur d'onde.
- **Interprétation.** À $l$ et $\lambda$ fixées, $A$ est proportionnelle à $c$ : c'est la base du **dosage spectrophotométrique** (droite d'étalonnage $A = f(c)$).
- **Unités.** (L·mol⁻¹·cm⁻¹) × cm × (mol·L⁻¹) = sans unité ✓.

![1. Cuve d'épaisseur l = 1,00 cm traversée par le faisceau : I0 en entrée, I atténué en sortie, A = log10(I0/I) = ε·l·c. 2. Droite d'étalonnage A = (ε·l)·c de pente 12,0 L·mol⁻¹·cm⁻¹, avec le point lu (c = 0,0400 mol/L ; A = 0,480)](img/01-beer-lambert-cuve.svg)

::: demonstration La loi de Beer-Lambert
**Données.** Un faisceau monochromatique d'intensité incidente $I_0$ traverse une tranche de solution d'épaisseur $\mathrm{d}l$ contenant l'espèce absorbante à la concentration $c$.

**On cherche.** La loi reliant l'absorbance $A$ à $l$ et $c$.

**Raisonnement.** Démonstration directe : la fraction de lumière absorbée par une tranche est proportionnelle à l'épaisseur et à la concentration.
**Étape 1, atténuation élémentaire.** Sur une épaisseur $\mathrm{d}l$, l'intensité perd une fraction proportionnelle à $\mathrm{d}l$ et à $c$ : $-\mathrm{d}I = k\, c\, I\, \mathrm{d}l$.

:::: calcul De l'atténuation élémentaire à la loi de Beer-Lambert
- [4] On sépare les variables : $\dfrac{\mathrm{d}I}{I} = -k\, c\, \mathrm{d}l$.
- [3] On intègre entre $0$ et $l$, et entre $I_0$ et $I$ : $\ln\!\left(\dfrac{I}{I_0}\right) = -k\, c\, l$.
- [2] On passe en logarithme décimal : $\log_{10}\!\left(\dfrac{I_0}{I}\right) = \dfrac{k}{\ln 10}\, c\, l$.
- [1] $A = \varepsilon\, l\, c$ avec $\varepsilon = \dfrac{k}{\ln 10}$.
::::

**Conclusion.** $A = \varepsilon\, l\, c$ : l'absorbance est proportionnelle à l'épaisseur de la cuve et à la concentration (unité : sans unité des deux côtés ✓).

**Source.** [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf)
:::

## Le spectre infrarouge : nombre d'onde ν̃ = 1/λ

En IR, l'axe des abscisses est le **nombre d'onde** $\tilde{\nu}$ (en cm⁻¹), inverse de la longueur d'onde :

$$\tilde{\nu} = \frac{1}{\lambda}$$

**Ce que cela représente.**

- **Données.** La longueur d'onde $\lambda$ du rayonnement infrarouge, en m (SI) ou en cm (usuel).
- **Résultat.** $\tilde{\nu}$ en m⁻¹ (SI) ou en cm⁻¹ (usuel) ; $1\ \text{cm}^{-1} = 100\ \text{m}^{-1}$.
- **Interprétation.** Chaque liaison vibre à une fréquence propre ; elle absorbe l'IR à un nombre d'onde caractéristique (table) : O–H vers $3\,300\ \text{cm}^{-1}$, C=O vers $1\,710\ \text{cm}^{-1}$, C–H vers $2\,900\ \text{cm}^{-1}$.
- **Unités.** $1/\text{m} = \text{m}^{-1}$ ✓.

## Le spectre RMN du proton : déplacement chimique et règle des n+1

En RMN du proton, chaque groupe de noyaux ¹H équivalents donne un signal caractérisé par son **déplacement chimique** $\delta$ (en ppm) :

$$\delta = \frac{\nu - \nu_{\text{réf}}}{\nu_{\text{réf}}} \times 10^{6}$$

**Ce que cela représente.**

- **Données.** La fréquence de résonance $\nu$ du signal, la fréquence de référence $\nu_{\text{réf}}$ du tétraméthylsilane (TMS, $\delta = 0$).
- **Résultat.** $\delta$ en ppm (partie par million), typiquement entre 0 et 12 ppm pour les protons.
- **Interprétation.** Plus le proton est entouré d'atomes électronégatifs, plus $\delta$ est grand. L'**aire** sous le signal (intégration) est proportionnelle au nombre de protons du groupe. La **multiplicité** du signal suit la règle des **n+1** : un proton possédant $n$ voisins sur le carbone adjacent donne un signal à $n+1$ pics.
- **Unités.** $\delta$ est sans unité (ppm) ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $A$ | absorbance (sans unité) | 0,480 pour le bain de cuivre à 810 nm |
| $T$ | transmittance $T = I/I_0$ | 33 \% de lumière transmise |
| $\varepsilon$ | coefficient d'absorption molaire (L·mol⁻¹·cm⁻¹) | 12,0 L·mol⁻¹·cm⁻¹ pour Cu²⁺ à 810 nm |
| $l$ | épaisseur de la cuve (cm) | cuve de 1,00 cm |
| $c$ | concentration (mol/L) | bain de rinçage à 0,40 mol/L |
| $\tilde{\nu}$ | nombre d'onde IR (cm⁻¹ ou m⁻¹) | bande C=O à 1\,710 cm⁻¹ |
| $\delta$ | déplacement chimique RMN (ppm) | CH₂ de l'éthanol à 3,7 ppm |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont le hertz ($1\ \text{Hz} = 1\ \text{s}^{-1}$), le joule ($1\ \text{J} = 1\ \text{kg·m}^2\text{·s}^{-2}$) et le nombre d'onde en $\text{m}^{-1}$. Le centimètre et le litre ne sont pas des unités SI : $1\ \text{cm} = 10^{-2}\ \text{m}$ et $1\ \text{L} = 10^{-3}\ \text{m}^3$.

**Exemple — le laser de marquage de la cellule de palettisation.** Le convoyeur (moteur 48 W), le robot à ventouses et l'automate M221 de la cellule sont équipés d'un laser de marquage de longueur d'onde $\lambda = 532\ \text{nm}$. On convertit **avant** de calculer : $532\ \text{nm} = 532 \times 10^{-9}\ \text{m} = 5{,}32 \times 10^{-7}\ \text{m}$. Fréquence du rayonnement :

$$\nu = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}\ \text{m/s}}{5{,}32 \times 10^{-7}\ \text{m}} = 5{,}64 \times 10^{14}\ \text{Hz}$$

Énergie d'un photon : $E = h\nu = 6{,}626 \times 10^{-34}\ \text{J·s} \times 5{,}64 \times 10^{14}\ \text{s}^{-1} = 3{,}74 \times 10^{-19}\ \text{J}$. **Vérification** : en passant par $E = \dfrac{hc}{\lambda} = \dfrac{6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}}{5{,}32 \times 10^{-7}} = 3{,}74 \times 10^{-19}\ \text{J}$ ✓ (même valeur, autre chemin).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $A = \log_{10}(I_0/I)$ | $I_0$, $I$ en W/m² (mêmes unités) | rapport sans unité, log d'un nombre sans unité ✓ |
| $A = \varepsilon\, l\, c$ | $\varepsilon$ en L·mol⁻¹·cm⁻¹, $l$ en cm, $c$ en mol/L | $(\text{L·mol}^{-1}\text{·cm}^{-1}) \times \text{cm} \times (\text{mol·L}^{-1})$ = sans unité ✓ |
| $\tilde{\nu} = 1/\lambda$ | $\lambda$ en m (SI) ou cm | $1/\text{m} = \text{m}^{-1}$ ; $1\ \text{cm}^{-1} = 100\ \text{m}^{-1}$ ✓ |
| $\delta = \dfrac{\nu-\nu_{\text{réf}}}{\nu_{\text{réf}}} \times 10^{6}$ | $\nu$ en Hz | rapport de deux Hz, fois 10⁶ : sans unité (ppm) ✓ |
| $E = h\nu = \dfrac{hc}{\lambda}$ | $h$ en J·s, $\nu$ en Hz, $c$ en m/s, $\lambda$ en m | $\text{J·s} \times \text{s}^{-1} = \text{J}$ ; $\text{J·s} \times \text{m·s}^{-1} / \text{m} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Dans $A = \varepsilon\, l\, c$, le $l$ en cm exige $\varepsilon$ en L·mol⁻¹·cm⁻¹ (et $c$ en mol/L). En SI strict, $l$ en m exige $\varepsilon$ en m²·mol⁻¹. Convertir **avant** de calculer, jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Liaisons de Lewis<br/>(2de)"] --> B["Niveaux d'énergie<br/>quantifiés"]
    B --> C["Spectroscopies<br/>UV, IR, RMN"]
    C --> D["Dosage d'un bain<br/>Beer-Lambert"]
    C --> E["Synthèses organiques<br/>contrôle des produits"]
    D --> F["Énergie du photon<br/>E = hν (chap. 8)"]
```

En seconde, vous avez construit les molécules avec les [liaisons de Lewis](../physique-chimie-seconde/06-structure-electronique-lewis.md) ; en première, vous avez relié masse et quantité de matière avec [la mole](../physique-chimie-premiere/01-quantite-matiere-solutions-avancees.md). Ce chapitre montre que la structure électronique se **lit** dans l'interaction lumière-matière : chaque spectre est une empreinte de la molécule.

Ce cours sert directement à contrôler les produits d'une [synthèse organique](02-syntheses-organiques.md) (pureté par IR et RMN, dosage par UV-visible). Il prépare aussi le [chapitre 8](08-ondes-em-quantique.md) sur l'énergie du photon $E = h\nu$, qui fonde toute la spectroscopie.

# Exemple travaillé

**Contrôler la concentration du bain de rinçage de la cellule de palettisation par spectrophotométrie UV-visible.** Le bain contient des ions cuivre(II) Cu²⁺, qui absorbent surtout à $\lambda_{max} = 810\ \text{nm}$, juste après le rouge visible, avec $\varepsilon = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1}$.

On prélève $V_0 = 10{,}0\ \text{mL}$ de bain, qu'on dilue à $V_f = 100\ \text{mL}$ avec de l'eau distillée. Dans une cuve de $l = 1{,}00\ \text{cm}$, on mesure $A = 0{,}480$ à 810 nm. Quelle est la concentration $C$ du bain ?

![1. Spectre d'absorption des ions Cu²⁺ : pic à λmax = 810 nm, absorbance mesurée A = 0,480. 2. Droite d'étalonnage A = ε·l·c de pente 12,0 L·mol⁻¹·cm⁻¹ avec l = 1,00 cm : le point (c = 0,0400 mol/L ; A = 0,480) est marqué](img/01-exemple-dosage-cu.svg)

**Étape 1, convertir les volumes.** $V_0 = 10{,}0\ \text{mL} = 0{,}0100\ \text{L}$ et $V_f = 100\ \text{mL} = 0{,}100\ \text{L}$.

**Étape 2, appliquer Beer-Lambert à la solution diluée.**

$$c_f = \frac{A}{\varepsilon \, l} = \frac{0{,}480}{12{,}0 \times 1{,}00} = 0{,}0400\ \text{mol/L}$$

**Étape 3, remonter au bain (dilution).** La dilution conserve la quantité de matière ([cours de 1re](../physique-chimie-premiere/01-quantite-matiere-solutions-avancees.md)) : $C \, V_0 = c_f \, V_f$, donc :

$$C = c_f \times \frac{V_f}{V_0} = 0{,}0400 \times \frac{0{,}100}{0{,}0100} = 0{,}400\ \text{mol/L}$$

**Étape 4, vérifier par l'autre chemin.** $A$ du bain non dilué aurait été $A = \varepsilon\, l\, C = 12{,}0 \times 1{,}00 \times 0{,}400 = 4{,}80$, soit une transmittance $T = 10^{-4{,}80} = 1{,}6 \times 10^{-5}$ : le bain pur est trop concentré pour une mesure fiable (A > 2), d'où la dilution ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

eps, l, A = 12.0, 1.00, 0.480        # L/mol/cm, cm, sans unite
V0, Vf = 0.0100, 0.100                # L (10,0 mL et 100 mL convertis)
c_f = A / (eps * l)
C = c_f * Vf / V0
print("c_f = A/(eps.l) =", fr(c_f, 4), "mol/L")
print("C = c_f.Vf/V0 =", fr(C, 3), "mol/L")
print("verif : A bain pur =", fr(eps * l * C, 2), ";  T =",
      format(10 ** (-eps * l * C), ".1e").replace(".", ","))
```

**Sur le schéma.**

- **Interprétation.** Le spectre (panneau 1) montre le pic d'absorption à $\lambda_{max} = 810\ \text{nm}$, où l'on mesure $A = 0{,}480$. La droite d'étalonnage (panneau 2) a pour pente $\varepsilon\, l = 12{,}0 \times 1{,}00 = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1}$ : le point marqué se lit $c_f = 0{,}480/12{,}0 = 0{,}0400\ \text{mol/L}$ ✓, et le facteur de dilution 10 ramène le bain à $C = 0{,}400\ \text{mol/L}$.

# Pièges classiques

> **Piège classique** : utiliser la loi de Beer-Lambert hors de sa plage de validité. Au-delà de $A \approx 2$ (soit $T < 1\ \%$), la réponse du détecteur n'est plus linéaire : ici, le bain pur donnerait $A = 4{,}80$, illisible. **Détection** : diluer pour viser $0{,}1 \lesssim A \lesssim 1$ et remonter par le facteur de dilution.

> **Piège n°2** : confondre absorbance $A$ et transmittance $T$, ou oublier le logarithme. Avec $T = 33\ \%$, ce n'est pas $A = 0{,}33$ mais $A = -\log_{10}(0{,}33) = 0{,}48$. **Détection** : toujours écrire $A = -\log_{10}(T)$ avant de lire la droite d'étalonnage.

> **Piège n°3** : en IR, confondre nombre d'onde $\tilde{\nu} = 1/\lambda$ (en cm⁻¹, grand pour les hautes fréquences) et longueur d'onde $\lambda$. La bande C=O à $1\,710\ \text{cm}^{-1}$ correspond à $\lambda = 1/1\,710 = 5{,}85 \times 10^{-4}\ \text{cm} = 5{,}85\ \text{µm}$, pas à 1\,710 µm. **Détection** : convertir $\text{cm}^{-1} \leftrightarrow \text{m}^{-1}$ (× 100) avant toute comparaison.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Absorbance d'une solution colorée

**Difficulté : 1/5**

Une solution de permanganate de potassium a pour coefficient d'absorption molaire $\varepsilon = 2\,450\ \text{L·mol}^{-1}\text{·cm}^{-1}$ à 525 nm. Cuve de $l = 1{,}00\ \text{cm}$, concentration $c = 2{,}00 \times 10^{-5}\ \text{mol/L}$. Calculer l'absorbance $A$.

**Solution**

$$A = \varepsilon \, l \, c = 2\,450 \times 1{,}00 \times 2{,}00 \times 10^{-5} = 0{,}0490$$

Vérification d'homogénéité : (L·mol⁻¹·cm⁻¹) × cm × (mol·L⁻¹) = sans unité ✓.

::: demonstration
**Données.** $\varepsilon = 2\,450\ \text{L·mol}^{-1}\text{·cm}^{-1}$ ; $l = 1{,}00\ \text{cm}$ ; $c = 2{,}00 \times 10^{-5}\ \text{mol/L}$.

**On cherche.** $A$.

**Raisonnement.** Démonstration directe : loi de Beer-Lambert $A = \varepsilon\, l\, c$.

**Conclusion.** $A = 0{,}0490$, sans unité.
:::

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

eps, l, c = 2450.0, 1.00, 2.00e-5
A = eps * l * c
print("A = eps.l.c =", fr(A, 4), "(sans unite)")
```

## Exercice 2 — Transmittance d'un échantillon

**Difficulté : 2/5**

Un échantillon transmet $T = 25\ \%$ de la lumière incidente. Calculer son absorbance $A$, puis l'épaisseur $l$ de cuve nécessaire pour obtenir $A = 1{,}00$ avec $\varepsilon = 4{,}00 \times 10^{3}\ \text{L·mol}^{-1}\text{·cm}^{-1}$ et $c = 5{,}00 \times 10^{-5}\ \text{mol/L}$.

**Solution**

$$A = -\log_{10}(T) = -\log_{10}(0{,}25) = 0{,}602$$

$$l = \frac{A}{\varepsilon \, c} = \frac{1{,}00}{4{,}00 \times 10^{3} \times 5{,}00 \times 10^{-5}} = \frac{1{,}00}{0{,}200} = 5{,}00\ \text{cm}$$

Vérification : $A = \varepsilon\, l\, c = 0{,}200 \times 5{,}00 = 1{,}00$ ✓.

::: demonstration
**Données.** $T = 0{,}25$ ; $\varepsilon = 4{,}00 \times 10^{3}\ \text{L·mol}^{-1}\text{·cm}^{-1}$ ; $c = 5{,}00 \times 10^{-5}\ \text{mol/L}$.

**On cherche.** $A$ puis $l$.

**Raisonnement.** Démonstration directe : $A = -\log_{10}(T)$, puis on isole $l$ dans Beer-Lambert ([équations, maths de 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)).

**Conclusion.** $A = 0{,}602$ ; $l = 5{,}00\ \text{cm}$. Unités : cm ✓.
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T = 0.25
A = -math.log10(T)
eps, c = 4.00e3, 5.00e-5
l = 1.00 / (eps * c)
print("A = -log10(T) =", fr(A, 3))
print("l = A/(eps.c) =", fr(l, 2), "cm ;  verif A =", fr(eps * l * c, 3))
```

## Exercice 3 — Dosage d'un bain de traitement de surface (dilution)

**Difficulté : 3/5**

Pour contrôler le bain de nickelage de la cellule de palettisation, on dose les ions Ni²⁺ (bleu-vert, $\lambda_{max} = 720\ \text{nm}$, $\varepsilon = 5{,}20\ \text{L·mol}^{-1}\text{·cm}^{-1}$). On prélève $V_0 = 25{,}0\ \text{mL}$ de bain dilués à $V_f = 250\ \text{mL}$ ; cuve $l = 1{,}00\ \text{cm}$, $A = 0{,}650$. Quelle est la concentration $C$ du bain ?

**Solution**

$$c_f = \frac{A}{\varepsilon \, l} = \frac{0{,}650}{5{,}20 \times 1{,}00} = 0{,}125\ \text{mol/L}$$

$$C = c_f \times \frac{V_f}{V_0} = 0{,}125 \times \frac{250}{25{,}0} = 1{,}25\ \text{mol/L}$$

Vérification : $A$ du bain pur aurait été $5{,}20 \times 1{,}25 = 6{,}5 > 2$ : la dilution était indispensable ✓.

::: demonstration
**Données.** $\varepsilon = 5{,}20\ \text{L·mol}^{-1}\text{·cm}^{-1}$ ; $l = 1{,}00\ \text{cm}$ ; $A = 0{,}650$ ; $V_0 = 25{,}0\ \text{mL}$ ; $V_f = 250\ \text{mL}$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : Beer-Lambert sur la fille, puis conservation de $n$ dans la dilution ($C V_0 = c_f V_f$).

**Conclusion.** $c_f = 0{,}125\ \text{mol/L}$ ; $C = 1{,}25\ \text{mol/L}$. Unités : mol/L ✓.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

eps, l, A = 5.20, 1.00, 0.650
V0, Vf = 25.0, 250.0                     # mL (meme unite des deux côtés)
c_f = A / (eps * l)
C = c_f * Vf / V0
print("c_f =", fr(c_f, 3), "mol/L ;  C =", fr(C, 2), "mol/L")
print("A bain pur =", fr(eps * l * C, 1), "(> 2 : dilution utile)")
```

## Exercice 4 — Lecture d'un spectre infrarouge

**Difficulté : 3/5**

Le spectre IR d'un liquide inconnu présente une bande large vers $3\,350\ \text{cm}^{-1}$ et une bande intense à $1\,715\ \text{cm}^{-1}$, et aucune bande vers $2\,200\ \text{cm}^{-1}$. Quelles liaisons peut-on attribuer ? L'espèce contient-elle un groupe O–H ? Un groupe C≡N ?

**Solution**

- Bande large vers $3\,350\ \text{cm}^{-1}$ : liaison **O–H** (alcool ou acide carboxylique, liaison hydrogène élargit la bande).
- Bande intense à $1\,715\ \text{cm}^{-1}$ : liaison **C=O** (carbonyle, cétone ou aldéhyde ou acide).
- Absence de bande vers $2\,200\ \text{cm}^{-1}$ : pas de liaison **C≡N** (nitrile).

Vérification : convertir $1\,715\ \text{cm}^{-1}$ en longueur d'onde : $\lambda = 1/1\,715\ \text{cm} = 5{,}83 \times 10^{-4}\ \text{cm} = 5{,}83\ \text{µm}$, bien dans le domaine IR (2,5 à 25 µm) ✓.

::: demonstration
**Données.** Bandes IR observées : 3\,350 cm⁻¹ (large), 1\,715 cm⁻¹ (intense) ; absente : 2\,200 cm⁻¹.

**On cherche.** Les liaisons correspondantes.

**Raisonnement.** Démonstration directe : lecture de la table des nombres d'onde caractéristiques.

**Conclusion.** O–H présent ; C=O présent ; C≡N absent.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

nu = 1715.0                            # cm^-1, bande C=O
lam_cm = 1.0 / nu
print("lambda = 1/nu =", format(lam_cm, ".2e").replace(".", ","), "cm =",
      fr(lam_cm * 1e4, 2), "µm")
print("domaine IR : 2,5 a 25 µm -> la bande est bien en IR")
```

## Exercice 5 — Spectre RMN de l'éthanol

**Difficulté : 4/5**

L'éthanol CH₃–CH₂–OH donne en RMN du proton trois signaux : un triplet à $\delta \approx 1{,}2\ \text{ppm}$ (intégration 3), un quadruplet à $\delta \approx 3{,}7\ \text{ppm}$ (intégration 2) et un singulet à $\delta \approx 2{,}6\ \text{ppm}$ (intégration 1). Justifier la multiplicité de chaque signal par la règle des n+1 et attribuer chaque signal à un groupe de protons.

**Solution**

- **CH₃** (3 H) : ses voisins sont les 2 H du CH₂, donc $n = 2$ et la multiplicité vaut $n + 1 = 3$ : **triplet**, intégration 3 ✓. δ ≈ 1,2 ppm (loin des atomes électronégatifs).
- **CH₂** (2 H) : ses voisins sont les 3 H du CH₃, donc $n = 3$ et la multiplicité vaut $n + 1 = 4$ : **quadruplet**, intégration 2 ✓. δ ≈ 3,7 ppm (proche de l'oxygène électronégatif, donc déblindé).
- **OH** (1 H) : le proton de l'hydroxyle échange rapidement, il ne couple pas : $n = 0$, multiplicité $1$ : **singulet**, intégration 1 ✓.

::: demonstration
**Données.** Structure CH₃–CH₂–OH ; règle des n+1 : multiplicité = n + 1, n = nombre de H voisins.

**On cherche.** Multiplicité et attribution des trois signaux.

**Raisonnement.** Démonstration directe : on compte les voisins de chaque groupe de protons équivalents.

**Conclusion.** CH₃ : triplet (n = 2) ; CH₂ : quadruplet (n = 3) ; OH : singulet (n = 0).
:::

```python run
for groupe, n_voisins, integ in [("CH3", 2, 3), ("CH2", 3, 2), ("OH", 0, 1)]:
    print(groupe, ": multiplicite n+1 =", n_voisins + 1, "; integration =",
          integ)
```

## Exercice 6 — Conversions SI en spectroscopie

**Difficulté : 4/5**

Un laser de l'atelier émet à $\lambda = 632{,}8\ \text{nm}$ (hélium-néon).

1. Convertir $\lambda$ en mètres, puis calculer le nombre d'onde $\tilde{\nu}$ en m⁻¹ puis en cm⁻¹.
2. Calculer la fréquence $\nu$ et l'énergie $E$ d'un photon de ce laser ($h = 6{,}626 \times 10^{-34}\ \text{J·s}$, $c = 3{,}00 \times 10^{8}\ \text{m/s}$).

**Solution**

1. $\lambda = 632{,}8\ \text{nm} = 6{,}328 \times 10^{-7}\ \text{m}$.

$$\tilde{\nu} = \frac{1}{\lambda} = \frac{1}{6{,}328 \times 10^{-7}} = 1{,}580 \times 10^{6}\ \text{m}^{-1} = 1{,}580 \times 10^{4}\ \text{cm}^{-1}$$

2. Fréquence et énergie :

$$\nu = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{6{,}328 \times 10^{-7}} = 4{,}74 \times 10^{14}\ \text{Hz}$$

$$E = h\nu = 6{,}626 \times 10^{-34} \times 4{,}74 \times 10^{14} = 3{,}14 \times 10^{-19}\ \text{J}$$

Vérification : $E = \dfrac{hc}{\lambda} = \dfrac{6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}}{6{,}328 \times 10^{-7}} = 3{,}14 \times 10^{-19}\ \text{J}$ ✓.

::: demonstration
**Données.** $\lambda = 632{,}8\ \text{nm}$ ; $h = 6{,}626 \times 10^{-34}\ \text{J·s}$ ; $c = 3{,}00 \times 10^{8}\ \text{m/s}$.

**On cherche.** $\tilde{\nu}$, $\nu$, $E$ en unités SI.

**Raisonnement.** Démonstration directe : conversion nm → m avant le calcul, puis $\tilde{\nu} = 1/\lambda$, $\nu = c/\lambda$, $E = h\nu$.

**Conclusion.** $\tilde{\nu} = 1{,}580 \times 10^{6}\ \text{m}^{-1} = 1{,}580 \times 10^{4}\ \text{cm}^{-1}$ ; $\nu = 4{,}74 \times 10^{14}\ \text{Hz}$ ; $E = 3{,}14 \times 10^{-19}\ \text{J}$. Unités : m⁻¹, s⁻¹, J ✓.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam = 632.8e-9                          # m (632,8 nm convertis)
h, c = 6.626e-34, 3.00e8
nu_tilde = 1.0 / lam
nu = c / lam
E = h * nu
print("nu_tilde =", format(nu_tilde, ".3e").replace(".", ","), "m^-1 =",
      format(nu_tilde / 100, ".2e").replace(".", ","), "cm^-1")
print("nu =", format(nu, ".2e").replace(".", ","), "Hz ;  E = h.nu =",
      format(E, ".2e").replace(".", ","), "J")
```

## Exercice 7 — Contrôle qualité du bain de rinçage de la cellule de palettisation (exercice pivot : spectrophotométrie en atelier)

**Difficulté : 5/5**

Dans la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221), les ventouses du robot sont rincées dans un bain contenant des ions Cu²⁺. Le cahier des charges exige $C = 0{,}400\ \text{mol/L}$ à $\pm 5\ \%$. On trace la droite d'étalonnage avec trois solutions étalons ($l = 1{,}00\ \text{cm}$, $\lambda = 810\ \text{nm}$, $\varepsilon = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1}$) :

| $c$ étalon (mol/L) | 0,0100 | 0,0200 | 0,0400 |
|---|---|---|---|
| $A$ mesurée | 0,120 | 0,240 | 0,480 |

On prélève $V_0 = 10{,}0\ \text{mL}$ de bain, dilué à $V_f = 100\ \text{mL}$ ; on mesure $A = 0{,}470$. Le bain est-il conforme ?

![1. La cellule de palettisation : convoyeur 48 W, robot à ventouses rincées dans le bain de Cu²⁺, automate M221. 2. Le poste de contrôle : spectrophotomètre (λ = 810 nm, cuve l = 1,00 cm), prélèvement V0 = 10,0 mL dilué à Vf = 100 mL, A = 0,470, donc c_f = 0,0392 mol/L et C = 0,392 mol/L, conforme (± 5 %)](img/01-pivot-bain-cuivre.svg)

**Rappel.** La dilution conserve la quantité de matière : $C \, V_0 = c_f \, V_f$ ([solutions et dilutions, cours de 1re](../physique-chimie-premiere/01-quantite-matiere-solutions-avancees.md)) ; la loi de Beer-Lambert donne $c_f = A/(\varepsilon\, l)$ (ce chapitre).

**Solution**

1. **Droite d'étalonnage.** Les trois points sont alignés sur $A = \varepsilon\, l\, c$ avec $\varepsilon\, l = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1}$ : pente mesurée $0{,}480/0{,}0400 = 12{,}0$ ✓ (loi vérifiée).

2. **Concentration de la solution diluée.**

$$c_f = \frac{A}{\varepsilon \, l} = \frac{0{,}470}{12{,}0 \times 1{,}00} = 0{,}0392\ \text{mol/L}$$

3. **Concentration du bain.**

$$C = c_f \times \frac{V_f}{V_0} = 0{,}0392 \times \frac{100}{10{,}0} = 0{,}392\ \text{mol/L}$$

4. **Décision.** Écart relatif : $\dfrac{|0{,}392 - 0{,}400|}{0{,}400} = 0{,}020 = 2{,}0\ \% < 5\ \%$ : **le bain est conforme** ✓.

::: demonstration
**Données.** $\varepsilon = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1}$ ; $l = 1{,}00\ \text{cm}$ ; $A = 0{,}470$ ; $V_0 = 10{,}0\ \text{mL}$ ; $V_f = 100\ \text{mL}$ ; cahier des charges $C = 0{,}400\ \text{mol/L}$ à ± 5 \%.

**On cherche.** $C$ et la conformité du bain.

**Raisonnement.** Démonstration directe : Beer-Lambert, conservation de $n$ à la dilution, puis comparaison à l'intervalle [0,380 ; 0,420] mol/L.
**Étape 1, droite d'étalonnage.** Pente $= 0{,}480/0{,}0400 = 12{,}0\ \text{L·mol}^{-1}\text{·cm}^{-1} = \varepsilon\, l$ ✓.
**Étape 2, solution diluée.** $c_f = 0{,}470/12{,}0 = 0{,}0392\ \text{mol/L}$.
**Étape 3, bain.** $C = 0{,}0392 \times 10 = 0{,}392\ \text{mol/L}$.

**Conclusion.** $C = 0{,}392\ \text{mol/L}$, écart 2,0 \% < 5 \% : bain conforme. Unités : mol/L ✓.

**Source.** [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf)
:::

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

eps, l, A = 12.0, 1.00, 0.470
V0, Vf = 10.0, 100.0
c_f = A / (eps * l)
C = c_f * Vf / V0
ecart = abs(C - 0.400) / 0.400 * 100
print("pente etalonnage :", fr(0.480 / 0.0400, 1), "L/mol/cm")
print("c_f =", fr(c_f, 4), "mol/L ;  C =", fr(C, 3), "mol/L")
print("ecart relatif =", fr(ecart, 1), "%  (< 5 % : conforme)")
```

**Sur le schéma.**

- **Interprétation.** Le poste de contrôle prélève $V_0 = 10{,}0\ \text{mL}$ de bain (panneau 1, cellule de palettisation) pour les diluer à $V_f = 100\ \text{mL}$. La mesure $A = 0{,}470$ à 810 nm donne $c_f = 0{,}0392\ \text{mol/L}$ sur la droite d'étalonnage, d'où $C = 0{,}392\ \text{mol/L}$ : dans l'intervalle [0,380 ; 0,420] mol/L, le bain est conforme.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle grandeur la loi de Beer-Lambert relie-t-elle à la concentration ?
2. $\varepsilon = 12$ L·mol⁻¹·cm⁻¹, $l = 1$ cm, $A = 0{,}24$. Combien vaut $c$ ?
3. Quelle spectroscopie reconnaît une liaison C=O ?
4. Pourquoi dilue-t-on un bain avant de le doser ?
5. Une absorbance de 1 laisse passer quelle part de la lumière ?

**Solution**

1. L'absorbance $A$ : elle est proportionnelle à $c$, tant que la solution est diluée. À revoir : [Loi de Beer-Lambert : A = ε·l·c](#loi-de-beer-lambert-a-l-c).
2. $0{,}24/12 = 0{,}020\,\text{mol/L}$. À revoir : [Exemple travaillé](#exemple-travaille).
3. L'infrarouge : bande forte vers 1 700 cm⁻¹. À revoir : [Le spectre infrarouge : nombre d'onde ν̃ = 1/λ](#le-spectre-infrarouge-nombre-d-onde-1).
4. Pour garder une absorbance inférieure à 2 environ, là où la mesure est fiable. À revoir : [Exercice 3 — Dosage d'un bain de traitement de surface (dilution)](#exercice-3-dosage-d-un-bain-de-traitement-de-surface-dilution).
5. Un dixième : $T = 10^{-1} = 10\ \%$. À revoir : [Exercice 2 — Transmittance d'un échantillon](#exercice-2-transmittance-d-un-echantillon).

## L'essentiel

- La loi de Beer-Lambert relie absorbance et concentration :
  - $\boldsymbol{A = \varepsilon\, l\, c}$
- L'absorbance se lit sur la transmittance :
  - $\boldsymbol{A = -\log_{10}(T) = \log_{10}\!\left(\dfrac{I_0}{I}\right)}$
- En infrarouge, on repère les liaisons par leur nombre d'onde :
  - $\boldsymbol{\tilde{\nu} = \dfrac{1}{\lambda}}\ \text{(en m}^{-1}\text{ ou cm}^{-1}\text{)}$
- En RMN du proton, le déplacement chimique et la règle des n+1 identifient les groupes de protons :
  - $\boldsymbol{\delta = \dfrac{\nu - \nu_{\text{réf}}}{\nu_{\text{réf}}} \times 10^{6}\ \text{ppm} \qquad \text{multiplicité} = n + 1}$
- L'énergie du photon fonde toute la spectroscopie :
  - $\boldsymbol{E = h\nu = \dfrac{hc}{\lambda}}$
- Image mentale : le spectre d'une molécule est son empreinte ; en UV-visible, on la transforme en balance (dosage) grâce à la droite $A = \varepsilon\, l\, c$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Relier absorbance et concentration | $A = \varepsilon\, l\, c$ | Les formules, exemple travaillé |
| Passer de la transmittance à l'absorbance | $A = -\log_{10}(T)$ | Exercice 2 |
| Doser une solution colorée | droite d'étalonnage $A = f(c)$, puis dilution | Exemple travaillé, exercice 7 |
| Identifier une liaison en IR | table des nombres d'onde $\tilde{\nu} = 1/\lambda$ | Exercice 4 |
| Attribuer un signal RMN | $\delta$ (ppm), intégration, règle des n+1 | Exercice 5 |
| Convertir une longueur d'onde en SI | $\lambda$ en m, $\tilde{\nu} = 1/\lambda$, $E = hc/\lambda$ | Exercice 6, Le regard du SI |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : absorbance, loi de Beer-Lambert et spectroscopies.
- [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf) : emploi de la loi de Beer-Lambert pour un dosage.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Spectral Colors » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/vision/specol.html) : longueurs d'onde des couleurs du visible.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Physics Girl (Dianna Cowern) : spectroscopie et empreintes moléculaires](https://www.youtube.com/results?search_query=spectroscopie+empreinte+moleculaire+lumiere)
- [YouTube — loi de Beer-Lambert, dosage spectrophotométrique, terminale](https://www.youtube.com/results?search_query=loi+de+Beer-Lambert+dosage+spectrophotometrie+terminale)
- [YouTube — spectre infrarouge, identification des liaisons, terminale](https://www.youtube.com/results?search_query=spectre+infrarouge+liaisons+terminale+physique+chimie)
- [YouTube — RMN du proton, règle des n+1, déplacement chimique, terminale](https://www.youtube.com/results?search_query=RMN+proton+regle+n%2B1+deplacement+chimique+terminale)
