---
id: Timmy-PHY-TLE-OEM-001
titre: Ondes électromagnétiques et introduction au quantique (E = hν)
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, ondes électromagnétiques, photon, énergie du photon, loi de Wien, effet photoélectrique, niveaux d'énergie, spectre de raies]
ordre: 8
resume: Dans le vide, toute onde électromagnétique se propage à c = 3,00×10⁸ m/s avec λ = c/ν. La lumière échange son énergie par paquets : le photon d'énergie E = hν = hc/λ (h = 6,626×10⁻³⁴ J·s). Les atomes n'échangent que des énergies quantifiées ΔE = hν, d'où les spectres de raies ; l'effet photoélectrique (E = W + E_c) fonde les barrières lumineuses de la cellule de palettisation.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [interférences, diffraction, Doppler](07-ondes-interferences-doppler.md) · [ondes, signaux, spectres (1re)](../physique-chimie-premiere/07-ondes-signaux-spectres.md) · **Sert à** : [spectroscopies UV-visible, IR, RMN (chap. 1)](01-structure-matiere-spectroscopies.md) · [électricité RLC (chap. 9)](09-electricite-rlc-resonance.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Ondes et signaux » : le photon, énergie d'un photon, effet photoélectrique, travail d'extraction, absorption et émission de photons

> **Au-delà du programme** · l'énergie du photon et les niveaux d'énergie ont été vus en première : ce chapitre les reprend avant l'effet photoélectrique. La loi de Wien est au programme d'enseignement scientifique.

**À la fin de ce cours, vous saurez :**

- passer d'une fréquence à une longueur d'onde (exercice 1) ;
- calculer l'énergie d'un photon (exercices 2 et 3) ;
- utiliser la loi de Wien (exercice 4) ;
- prévoir un effet photoélectrique (exercice 5) ;
- compter des photons et vérifier une barrière lumineuse (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le spectre électromagnétique

Une onde électromagnétique (OEM) est une perturbation du champ électromagnétique qui se propage dans le vide à la célérité $c = 3{,}00 \times 10^{8}\ \text{m/s}$, avec la relation fondamentale :

$$\lambda = \frac{c}{\nu}$$

Le spectre des OEM s'étend des ondes radio ($\nu$ de quelques kHz) aux rayons gamma ($\nu > 10^{19}$ Hz), en passant par l'infrarouge, le visible (400–800 nm), l'ultraviolet, les rayons X. La lumière visible n'est qu'une toute petite plage de ce spectre.

![1. Échelle du spectre électromagnétique : radio, micro-ondes, infrarouge, visible (400–800 nm), ultraviolet, rayons X, gamma, avec λ = c/ν. 2. Le photon : paquet d'énergie E = hν = hc/λ. 3. Niveaux d'énergie d'un atome : transition ΔE = hν, spectre de raies](img/08-spectre-oem.svg)

À l'atelier GMP, la barrière lumineuse de la cellule de palettisation (convoyeur 48 W, automate M221) utilise une LED infrarouge et une photodiode. La lumière y libère des électrons, ce qui crée un courant. C'est un effet photoélectrique dit interne : l'électron reste dans le matériau.

::: facile
La lumière va très vite dans le vide.
Sa longueur d'onde et sa fréquence sont liées : λ = c/ν.
La lumière échange son énergie par paquets : les photons.
Un photon d'énergie E vaut E = h·ν.
Un atome n'échange que certaines énergies : ses raies.
:::

## Le photon : l'énergie de la lumière est quantifiée

L'énergie transportée par la lumière n'est pas continue : elle est portée par des **photons**, chacun d'énergie :

$$E = h\nu = \frac{hc}{\lambda}$$

avec $h = 6{,}626 \times 10^{-34}\ \text{J·s}$ la constante de Planck. Un atome excité ne peut émettre ou absorber qu'un photon d'énergie égale à l'écart $\Delta E$ entre deux de ses niveaux d'énergie : $\Delta E = h\nu$. C'est l'origine des **spectres de raies** (voir [chapitre 1](01-structure-matiere-spectroscopies.md)).

::: facile
La lumière transporte l'énergie par petits paquets.
Un paquet s'appelle un photon.
Un photon bleu a plus d'énergie qu'un photon rouge.
Un atome absorbe seulement certains photons.
:::

> **À retenir** : une OEM se propage à $c = 3{,}00 \times 10^{8}\ \text{m/s}$ dans le vide avec $\lambda = c/\nu$ ; le photon a pour énergie $E = h\nu = hc/\lambda$. Un atome n'échange que $\Delta E = h\nu$, d'où les raies ; la loi de Wien $\lambda_{max} T = 2{,}898 \times 10^{-3}\ \text{m·K}$ ; l'effet photoélectrique : $h\nu = W + E_{c,max}$.

# Les formules

## Propagation des OEM : λ = c/ν

$$c = \lambda\,\nu \qquad \text{donc} \qquad \lambda = \frac{c}{\nu}$$

**Ce que cela représente.**

- **Données.** La fréquence $\nu$ (Hz) de l'OEM ; dans le vide, $c = 3{,}00 \times 10^{8}\ \text{m/s}$ (dans l'air, $c \approx 3{,}00 \times 10^{8}\ \text{m/s}$ aussi).
- **Résultat.** La longueur d'onde $\lambda$ en mètres.
- **Interprétation.** Une onde radio à 100 MHz a $\lambda = 3$ m ; la lumière verte à 600 THz a $\lambda = 500$ nm.
- **Unités.** m/s ÷ s⁻¹ = m ✓.

## Énergie du photon : E = hν = hc/λ

$$E = h\nu = \frac{hc}{\lambda} \qquad \text{avec} \qquad h = 6{,}626 \times 10^{-34}\ \text{J·s}$$

**Ce que cela représente.**

- **Données.** La fréquence $\nu$ (Hz) ou la longueur d'onde $\lambda$ (m) dans le vide.
- **Résultat.** L'énergie $E$ d'un photon, en joules (souvent exprimée en électronvolts : $1\ \text{eV} = 1{,}602 \times 10^{-19}\ \text{J}$).
- **Interprétation.** Un photon de lumière verte ($\lambda = 500$ nm) a $E = 3{,}97 \times 10^{-19}\ \text{J} = 2{,}48$ eV ; un photon radio à 100 MHz a $E = 6{,}6 \times 10^{-26}$ J : la lumière visible est bien plus « énergétique » photon par photon.
- **Unités.** J·s × s⁻¹ = J ✓ ; J·s × m·s⁻¹ / m = J ✓.

::: demonstration L'énergie du photon vient de la relation de Planck-Einstein
**Données.** Constante de Planck $h = 6{,}626 \times 10^{-34}\ \text{J·s}$ ; célérité $c = 3{,}00 \times 10^{8}\ \text{m/s}$.

**On cherche.** $E$ en fonction de $\lambda$.

**Raisonnement.** Démonstration directe : $E = h\nu$ (relation de Planck-Einstein) et $\nu = c/\lambda$ pour une OEM dans le vide.
**Étape 1, fréquence.** $\nu = \dfrac{c}{\lambda}$.

:::: calcul De hν à hc/λ
- [4] $E = h\nu$ (un photon d'une OEM de fréquence $\nu$ a pour énergie $h\nu$).
- [3] Dans le vide, $\nu = c/\lambda$.
- [2] $E = h\dfrac{c}{\lambda} = \dfrac{hc}{\lambda}$.
- [1] $E = \dfrac{6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}}{\lambda} = \dfrac{1{,}988 \times 10^{-25}}{\lambda}\ \text{J}$ (λ en m).
::::

**Conclusion.** $E = hc/\lambda$ (unité : J ✓), directement proportionnelle à la fréquence, inversement proportionnelle à la longueur d'onde.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Photoelectric Effect » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/mod2.html)
:::

## Niveaux d'énergie de l'atome : ΔE = hν

Un atome possède des niveaux d'énergie quantifiés $E_n$. Lors d'une transition du niveau $E_p$ vers $E_n$ (avec $E_p > E_n$), il émet un photon :

$$\Delta E = E_p - E_n = h\nu = \frac{hc}{\lambda}$$

**Ce que cela représente.**

- **Données.** Les énergies des deux niveaux (J) ou la longueur d'onde de la raie émise (m).
- **Résultat.** La fréquence $\nu$ de la raie ; le spectre de l'atome est un ensemble de raies (spectre de raies, [chapitre 1](01-structure-matiere-spectroscopies.md)).
- **Interprétation.** Pour l'hydrogène, la raie Hα (transition $n = 3 \rightarrow n = 2$) est à $\lambda = 656$ nm (rouge).
- **Unités.** J = J·s × s⁻¹ ✓.

## Loi de Wien : λ_max·T = 2,898×10⁻³ m·K

Le rayonnement thermique d'un corps chaud a un spectre continu dont le maximum d'émission vérifie :

$$\lambda_{max}\, T = 2{,}898 \times 10^{-3}\ \text{m·K}$$

**Ce que cela représente.**

- **Données.** La température $T$ du corps (en kelvin, unité SI).
- **Résultat.** $\lambda_{max}$ (m), longueur d'onde du maximum d'émission.
- **Interprétation.** Un filament de lampe à $T = 2\,800$ K émet surtout dans l'infrarouge ($\lambda_{max} = 1{,}04\ \text{µm}$) ; le Soleil à 5 800 K émet dans le visible ($\lambda_{max} = 500$ nm, vert).
- **Unités.** m·K ✓.

## Effet photoélectrique : hν = W + E_c,max

Quand un photon d'énergie $h\nu$ arrive sur un métal de **travail d'extraction** $W$, il peut arracher un électron d'énergie cinétique maximale $E_{c,max}$ :

$$h\nu = W + E_{c,max}$$

**Ce que cela représente.**

- **Données.** La fréquence $\nu$ (ou $\lambda$) de la lumière, le travail d'extraction $W$ du métal (J ou eV).
- **Résultat.** $E_{c,max}$ de l'électron arraché. Il n'y a **aucun** électron arraché si $h\nu < W$ (fréquence seuil $\nu_s = W/h$).
- **Interprétation.** La photodiode de la barrière lumineuse suit la même règle de seuil. $W$ y désigne l'énergie minimale qui libère un électron dans le matériau (environ 1,1 eV pour le silicium). Le photon infrarouge doit avoir $h\nu > W$ pour créer un courant.
- **Unités.** J = J + J ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $c$ | célérité de la lumière dans le vide, $3{,}00 \times 10^{8}\ \text{m/s}$ | laser de marquage de la cellule |
| $h$ | constante de Planck, $6{,}626 \times 10^{-34}\ \text{J·s}$ | constante du SI (CODATA) |
| $E$ | énergie d'un photon (J) | photon IR à 880 nm : 2,26×10⁻¹⁹ J = 1,41 eV |
| $\nu$ | fréquence (Hz = s⁻¹) | lumière verte : 6,0×10¹⁴ Hz |
| $\lambda$ | longueur d'onde (m) | barrière LED : 880 nm |
| $W$ | travail d'extraction d'un métal (J ou eV) | césium : environ 2 eV |
| $E_{c,max}$ | énergie cinétique max de l'électron arraché (J) | E_c,max = hν − W |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont le hertz ($1\ \text{Hz} = 1\ \text{s}^{-1}$), le joule ($1\ \text{J} = 1\ \text{kg·m}^2\text{·s}^{-2}$) et le watt ($1\ \text{W} = 1\ \text{J/s}$) ; la constante de Planck s'exprime en $\text{J·s} = \text{kg·m}^2\text{·s}^{-1}$. L'électronvolt n'est pas une unité SI : $1\ \text{eV} = 1{,}602 \times 10^{-19}\ \text{J}$ ; le nanomètre : $1\ \text{nm} = 10^{-9}\ \text{m}$.

**Exemple — l'éclairage LED de la cellule de palettisation.** La cellule (convoyeur 48 W, robot à ventouses, automate M221) est éclairée par des dalles LED de puissance totale $P = 500\ \text{W}$.

On suppose que toute cette puissance devient de la lumière à $\lambda = 550\ \text{nm}$ : c'est un maximum, une vraie LED en convertit moins de la moitié. On convertit **avant** de calculer : $\lambda = 550 \times 10^{-9}\ \text{m} = 5{,}50 \times 10^{-7}\ \text{m}$. Énergie d'un photon :

$$E = \frac{hc}{\lambda} = \frac{6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}}{5{,}50 \times 10^{-7}} = \frac{1{,}988 \times 10^{-25}}{5{,}50 \times 10^{-7}} = 3{,}61 \times 10^{-19}\ \text{J}$$

Nombre de photons émis par seconde : $N = \dfrac{P}{E} = \dfrac{500}{3{,}61 \times 10^{-19}} = 1{,}38 \times 10^{21}\ \text{photons/s}$. En une heure ($\Delta t = 3\,600$ s) : énergie $E_{tot} = P \times \Delta t = 500 \times 3\,600 = 1{,}8 \times 10^{6}\ \text{J} = 1{,}8\ \text{MJ}$, soit $N_{tot} = 1{,}8 \times 10^{6}/3{,}61 \times 10^{-19} = 5{,}0 \times 10^{24}$ photons. **Vérification** : $E_{tot} = N_{tot} \times E$ ✓ ; et $500\ \text{W} = 500\ \text{J/s}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $c = \lambda\nu$ | $\lambda$ en m, $\nu$ en Hz = s⁻¹ | m × s⁻¹ = m/s ✓ |
| $E = h\nu = hc/\lambda$ | $h$ en J·s, $\nu$ en Hz, $c$ en m/s, $\lambda$ en m | J·s × s⁻¹ = J ; J·s × m·s⁻¹ / m = J ✓ |
| $\Delta E = h\nu$ | $E$ en J, $\nu$ en Hz | J ✓ |
| $\lambda_{max} T = 2{,}898 \times 10^{-3}\ \text{m·K}$ | $T$ en K | m·K ✓ |
| $h\nu = W + E_{c,max}$ | toutes en J (ou toutes en eV) | J ✓ |
| $N = P/E$ | $P$ en W = J/s, $E$ en J | (J/s)/J = s⁻¹ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $h\nu = W + E_{c,max}$, tout en joules (convertir les eV : $2{,}0\ \text{eV} = 3{,}20 \times 10^{-19}\ \text{J}$ **avant**). Le nanomètre vaut 10⁻⁹ m.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ondes, Doppler<br/>(chap. 7)"] --> B["OEM : c = λν<br/>dans le vide"]
    B --> C["Photon :<br/>E = hν = hc/λ"]
    C --> D["Niveaux d'énergie :<br/>ΔE = hν, raies"]
    C --> E["Effet photoélectrique<br/>hν = W + E_c"]
    D --> F["Spectroscopies<br/>(chap. 1)"]
```

Le [chapitre 7](07-ondes-interferences-doppler.md) a traité les ondes (diffraction, interférences, Doppler) ; ce chapitre précise que la **lumière** est une OEM de célérité $c$ et que son énergie est quantifiée en photons. Les [spectroscopies du chapitre 1](01-structure-matiere-spectroscopies.md) s'en servent : chaque raie d'un spectre est un photon d'énergie $\Delta E = h\nu$.

Ce cours sert à comprendre la barrière lumineuse (photodiode) et le laser de marquage de la cellule de palettisation, et il prépare le [chapitre 9](09-electricite-rlc-resonance.md) sur les signaux électriques périodiques.

# Exemple travaillé

**La raie rouge de l'hydrogène.** L'atome d'hydrogène émet une raie à $\lambda = 656\ \text{nm}$ (raie Hα, transition $n = 3 \rightarrow n = 2$). Calculer la fréquence $\nu$, l'énergie du photon $E$ en joules puis en eV, et l'écart d'énergie $\Delta E$ entre les deux niveaux.

![1. Spectre de raies de l'hydrogène dans le visible : raies à 410, 434, 486 et 656 nm. 2. Transition n = 3 → n = 2 : émission d'un photon d'énergie ΔE = hν = hc/λ = 3,03×10⁻¹⁹ J = 1,89 eV à λ = 656 nm, ν = 4,57×10¹⁴ Hz](img/08-exemple-raie.svg)

**Étape 1, convertir.** $\lambda = 656\ \text{nm} = 6{,}56 \times 10^{-7}\ \text{m}$.

**Étape 2, la fréquence.**

$$\nu = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{6{,}56 \times 10^{-7}} = 4{,}57 \times 10^{14}\ \text{Hz}$$

**Étape 3, l'énergie du photon.**

$$E = h\nu = 6{,}626 \times 10^{-34} \times 4{,}57 \times 10^{14} = 3{,}03 \times 10^{-19}\ \text{J}$$

En électronvolts : $E = \dfrac{3{,}03 \times 10^{-19}}{1{,}602 \times 10^{-19}} = 1{,}89\ \text{eV}$.

**Étape 4, l'écart de niveaux.** $\Delta E = E_{3} - E_{2} = h\nu = 3{,}03 \times 10^{-19}\ \text{J} = 1{,}89\ \text{eV}$ ✓.

**Étape 5, vérifier par l'autre formule.** $E = \dfrac{hc}{\lambda} = \dfrac{1{,}988 \times 10^{-25}}{6{,}56 \times 10^{-7}} = 3{,}03 \times 10^{-19}\ \text{J}$ ✓ (même valeur).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

h, c = 6.626e-34, 3.00e8
lam = 656e-9
nu = c / lam
E = h * nu
print("nu = c/lambda =", format(nu, ".2e").replace(".", ","), "Hz")
print("E = h.nu =", format(E, ".2e").replace(".", ","), "J =",
      fr(E / 1.602e-19, 2), "eV")
print("autre chemin : E = hc/lambda =",
      format(h * c / lam, ".2e").replace(".", ","), "J")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 montre les quatre raies visibles de l'hydrogène (656, 486, 434, 410 nm). Le panneau 2 isole la transition $n = 3 \rightarrow n = 2$ : le photon émis à $\lambda = 656$ nm a $\nu = 4{,}57 \times 10^{14}$ Hz et $E = 3{,}03 \times 10^{-19}$ J = 1,89 eV ✓.

# Pièges classiques

> **Piège classique** : confondre fréquence $\nu$ et longueur d'onde $\lambda$, ou oublier que $c = \lambda\nu$ exige les unités SI. Avec $\lambda = 656$ nm non converti, on trouverait $\nu = 3{,}00 \times 10^{8}/656 = 4{,}57 \times 10^{5}$ Hz, absurde pour de la lumière. **Détection** : convertir nm → m (× 10⁻⁹) avant, d'où $\nu = 4{,}57 \times 10^{14}$ Hz.

> **Piège n°2** : mélanger joules et électronvolts dans $h\nu = W + E_{c,max}$. Si $W = 2{,}0$ eV et $h\nu$ en joules, l'égalité est fausse. **Détection** : tout convertir en joules (1 eV = 1,602×10⁻¹⁹ J) avant, ou tout en eV (hν en eV = 1240/λ(nm)).

> **Piège n°3** : croire que l'intensité lumineuse change l'énergie des photons. L'intensité (W/m²) change le **nombre** de photons par seconde, pas leur énergie individuelle $E = h\nu$. Un photon de longueur d'onde 656 nm a toujours 1,89 eV, qu'il soit émis par une LED ou un laser puissant.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Onde radio

**Difficulté : 1/5**

Une station de radio émet à $\nu = 100\ \text{MHz}$. Calculer la longueur d'onde $\lambda$ de l'onde émise (dans le vide, $c = 3{,}00 \times 10^{8}\ \text{m/s}$).

**Solution**

$$\lambda = \frac{c}{\nu} = \frac{3{,}00 \times 10^{8}}{100 \times 10^{6}} = \frac{3{,}00 \times 10^{8}}{1{,}00 \times 10^{8}} = 3{,}00\ \text{m}$$

::: demonstration
**Données.** $\nu = 100$ MHz = 10⁸ Hz ; $c = 3{,}00 \times 10^{8}$ m/s.

**On cherche.** $\lambda$.

**Raisonnement.** Démonstration directe : $c = \lambda\nu$, conversion MHz → Hz avant.

**Conclusion.** $\lambda = 3{,}00$ m. Unité : m ✓.
:::

```python run
c, nu = 3.00e8, 100e6
print("lambda = c/nu =", format(c / nu, ".2f").replace(".", ","), "m")
```

## Exercice 2 — Photon UV

**Difficulté : 2/5**

Un photon ultraviolet a pour longueur d'onde $\lambda = 250\ \text{nm}$. Calculer son énergie $E$ en joules, puis en eV ($1\ \text{eV} = 1{,}602 \times 10^{-19}\ \text{J}$).

**Solution**

$\lambda = 2{,}50 \times 10^{-7}\ \text{m}$.

$$E = \frac{hc}{\lambda} = \frac{1{,}988 \times 10^{-25}}{2{,}50 \times 10^{-7}} = 7{,}95 \times 10^{-19}\ \text{J}$$

$$E = \frac{7{,}95 \times 10^{-19}}{1{,}602 \times 10^{-19}} = 4{,}96\ \text{eV}$$

::: demonstration
**Données.** $\lambda = 250$ nm = 2,50×10⁻⁷ m ; $h = 6{,}626 \times 10^{-34}\ \text{J·s}$ ; $c = 3{,}00 \times 10^{8}\ \text{m/s}$.

**On cherche.** $E$ en J puis en eV.

**Raisonnement.** Démonstration directe : $E = hc/\lambda$, puis conversion J → eV.

**Conclusion.** $E = 7{,}95 \times 10^{-19}$ J = 4,96 eV. Unités : J, eV ✓.
:::

```python run
h, c = 6.626e-34, 3.00e8
lam = 250e-9
E = h * c / lam
print("E =", format(E, ".2e").replace(".", ","), "J =",
      format(E / 1.602e-19, ".2f").replace(".", ","), "eV")
```

## Exercice 3 — Raie bleue de l'hydrogène

**Difficulté : 3/5**

L'hydrogène émet une raie à $\lambda = 486\ \text{nm}$ (transition $n = 4 \rightarrow n = 2$). Calculer $\nu$ et $\Delta E = h\nu$. Cette raie est-elle dans le visible ?

**Solution**

$$\nu = \frac{c}{\lambda} = \frac{3{,}00 \times 10^{8}}{4{,}86 \times 10^{-7}} = 6{,}17 \times 10^{14}\ \text{Hz}$$

$$\Delta E = h\nu = 6{,}626 \times 10^{-34} \times 6{,}17 \times 10^{14} = 4{,}09 \times 10^{-19}\ \text{J} = 2{,}55\ \text{eV}$$

486 nm est dans le visible (400–800 nm) : raie bleu-vert ✓.

::: demonstration
**Données.** $\lambda = 486$ nm.

**On cherche.** $\nu$ et $\Delta E$.

**Raisonnement.** Démonstration directe : $c = \lambda\nu$, puis $\Delta E = h\nu$.

**Conclusion.** $\nu = 6{,}17 \times 10^{14}$ Hz ; $\Delta E = 4{,}09 \times 10^{-19}$ J = 2,55 eV. Unités : Hz, J ✓.
:::

```python run
import math
h, c = 6.626e-34, 3.00e8
lam = 486e-9
nu = c / lam
print("nu =", format(nu, ".2e").replace(".", ","), "Hz ;  Delta E =",
      format(h * nu, ".2e").replace(".", ","), "J =",
      format(h * nu / 1.602e-19, ".2f").replace(".", ","), "eV")
```

## Exercice 4 — Loi de Wien d'un filament de lampe

**Difficulté : 3/5**

Le filament d'une lampe de la cellule de palettisation est à $T = 2\,800\ \text{K}$. Calculer $\lambda_{max}$ et dire dans quel domaine elle se situe. Pourquoi la lampe émet-elle surtout dans l'infrarouge (chaleur) ?

**Solution**

$$\lambda_{max} = \frac{2{,}898 \times 10^{-3}}{T} = \frac{2{,}898 \times 10^{-3}}{2\,800} = 1{,}035 \times 10^{-6}\ \text{m} = 1{,}04\ \text{µm}$$

1,04 µm est dans l'infrarouge (au-delà de 800 nm). La lampe émet surtout de la chaleur (IR) et peu de lumière visible — d'où son mauvais rendement lumineux, d'où les LED.

::: demonstration
**Données.** $T = 2\,800$ K ; loi de Wien $\lambda_{max} T = 2{,}898 \times 10^{-3}$ m·K.

**On cherche.** $\lambda_{max}$ et le domaine.

**Raisonnement.** Démonstration directe : on isole $\lambda_{max}$, comparaison au visible (400–800 nm).

**Conclusion.** $\lambda_{max} = 1{,}04\ \text{µm}$ (infrarouge). Unités : m ✓.
:::

```python run
lam_max = 2.898e-3 / 2800
print("lambda_max =", format(lam_max * 1e6, ".2f").replace(".", ","),
      "µm (infrarouge, > 800 nm)")
```

## Exercice 5 — Effet photoélectrique dans une cellule à vide

**Difficulté : 4/5**

Une cellule photoélectrique contient une plaque de métal dont le travail d'extraction vaut $W = 2{,}0\ \text{eV}$. On éclaire la plaque avec une LED à $\lambda = 880\ \text{nm}$.

1. Calculer $h\nu$ en eV. Y a-t-il arrachement d'électrons ?
2. Calculer la fréquence seuil $\nu_s$.
3. Si on éclaire à $\lambda = 500\ \text{nm}$, calculer $E_{c,max}$ en eV.

**Solution**

1. $E = \dfrac{hc}{\lambda} = \dfrac{1{,}988 \times 10^{-25}}{8{,}80 \times 10^{-7}} = 2{,}26 \times 10^{-19}\ \text{J} = \dfrac{2{,}26 \times 10^{-19}}{1{,}602 \times 10^{-19}} = 1{,}41\ \text{eV}$. Comme $1{,}41\ \text{eV} < W = 2{,}0\ \text{eV}$ : **aucun électron arraché** (la LED infrarouge ne convient pas à cette cellule).

2. $\nu_s = \dfrac{W}{h} = \dfrac{2{,}0 \times 1{,}602 \times 10^{-19}}{6{,}626 \times 10^{-34}} = 4{,}84 \times 10^{14}\ \text{Hz}$ (soit $\lambda_s = c/\nu_s = 620$ nm : il faut du visible rouge ou plus court).

3. À 500 nm : $h\nu = \dfrac{1{,}988 \times 10^{-25}}{5{,}00 \times 10^{-7}} = 3{,}98 \times 10^{-19}\ \text{J} = 2{,}48\ \text{eV}$, donc $E_{c,max} = h\nu - W = 2{,}48 - 2{,}0 = 0{,}48\ \text{eV}$.

::: demonstration
**Données.** $W = 2{,}0$ eV = 3,20×10⁻¹⁹ J ; $\lambda = 880$ nm puis 500 nm.

**On cherche.** $h\nu$, $\nu_s$, $E_{c,max}$.

**Raisonnement.** Démonstration directe : $E = hc/\lambda$ (conversion eV ↔ J avant), seuil $\nu_s = W/h$, puis $E_{c,max} = h\nu - W$.

**Conclusion.** à 880 nm : 1,41 eV < W (pas d'effet) ; $\nu_s = 4{,}84 \times 10^{14}$ Hz ; à 500 nm : $E_{c,max} = 0{,}48$ eV. Unités : eV, Hz ✓.
:::

```python run
h, c, eV = 6.626e-34, 3.00e8, 1.602e-19
W = 2.0 * eV
for lam_nm in (880, 500):
    E = h * c / (lam_nm * 1e-9)
    print("lambda =", lam_nm, "nm : E =",
          format(E / eV, ".2f").replace(".", ","), "eV ;  E_c,max =",
          format((E - W) / eV, ".2f").replace(".", ","), "eV")
nu_s = W / h
print("nu_seuil =", format(nu_s, ".2e").replace(".", ","), "Hz ;  lambda_s =",
      format(c / nu_s * 1e9, ".0f").replace(".", ","), "nm")
```

## Exercice 6 — Nombre de photons d'une LED

**Difficulté : 4/5**

Une LED de la cellule de palettisation émet une puissance lumineuse $P = 10\ \text{W}$ à $\lambda = 550\ \text{nm}$ (on suppose toute la lumière émise à cette longueur d'onde). Calculer l'énergie d'un photon, puis le nombre de photons émis par seconde, et par heure.

**Solution**

$$E = \frac{hc}{\lambda} = \frac{1{,}988 \times 10^{-25}}{5{,}50 \times 10^{-7}} = 3{,}61 \times 10^{-19}\ \text{J}$$

$$N = \frac{P}{E} = \frac{10}{3{,}61 \times 10^{-19}} = 2{,}77 \times 10^{19}\ \text{photons/s}$$

Par heure : $N_{h} = N \times 3\,600 = 9{,}96 \times 10^{22}$ photons.

Vérification : $E_{tot}$ en 1 h = 10 × 3600 = 3,6×10⁴ J = 36 kJ ; $N_h \times E = 9{,}96 \times 10^{22} \times 3{,}61 \times 10^{-19} = 3{,}6 \times 10^{4}$ J ✓.

::: demonstration
**Données.** $P = 10$ W ; $\lambda = 550$ nm.

**On cherche.** $E$, $N$ (s⁻¹) et $N_h$.

**Raisonnement.** Démonstration directe : $E = hc/\lambda$, $N = P/E$ (puissance = énergie par seconde), $N_h = N \times 3\,600$.

**Conclusion.** $E = 3{,}61 \times 10^{-19}$ J ; $N = 2{,}77 \times 10^{19}$ s⁻¹ ; $N_h = 9{,}96 \times 10^{22}$. Unités : J, s⁻¹ ✓.
:::

```python run
h, c = 6.626e-34, 3.00e8
P, lam = 10.0, 550e-9
E = h * c / lam
N = P / E
print("E =", format(E, ".2e").replace(".", ","), "J ;  N = P/E =",
      format(N, ".2e").replace(".", ","), "photons/s")
print("par heure :", format(N * 3600, ".2e").replace(".", ","))
print("verif : N_h.E =", format(N * 3600 * E, ".1e").replace(".", ","),
      "J = P.3600 =", format(P * 3600, ".1e").replace(".", ","), "J")
```

## Exercice 7 — Barrière lumineuse de la cellule de palettisation (exercice pivot : photon et photodiode en atelier)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) est équipée d'une barrière lumineuse : une LED émettrice infrarouge ($\lambda_e = 880\ \text{nm}$, $P = 0{,}10\ \text{W}$) face à une photodiode. Dans celle-ci, il faut au moins $W = 1{,}0\ \text{eV}$ pour libérer un électron. Une caisse coupe le faisceau.

![1. La barrière lumineuse de la cellule de palettisation : LED IR à 880 nm (P = 0,10 W) et photodiode (W = 1,0 eV) de part et d'autre du convoyeur 48 W ; l'automate M221 compte les caisses. 2. Le bilan : E_photon = 2,26×10⁻¹⁹ J = 1,41 eV > W = 1,0 eV → effet photoélectrique OK ; N = P/E = 4,4×10¹⁷ photons/s ; E_c,max = 0,41 eV ; fréquence seuil 2,42×10¹⁴ Hz ; décision : la barrière fonctionne, une caisse coupe le faisceau → l'automate compte](img/08-pivot-photodiode.svg)

**Rappel.** L'énergie du photon $E = h\nu = hc/\lambda$ (ce chapitre) ; les ondes électromagnétiques et leur célérité $c$ ont été vues au [chapitre 7](07-ondes-interferences-doppler.md) ; le spectre IR et les spectroscopies au [chapitre 1](01-structure-matiere-spectroscopies.md).

1. Calculer l'énergie du photon émis par la LED (en J puis en eV). L'effet photoélectrique a-t-il lieu dans la photodiode ($W = 1{,}0\ \text{eV}$) ?
2. Calculer l'énergie en excès $E_{c,max}$ de l'électron libéré et la fréquence seuil $\nu_s$ de la photodiode.
3. Calculer le nombre de photons émis par seconde par la LED ($P = 0{,}10\ \text{W}$).
4. Décision : la barrière détecte-t-elle une caisse ? Quel signal l'automate M221 reçoit-il quand le faisceau est coupé ?

**Solution**

1. $E = \dfrac{hc}{\lambda} = \dfrac{1{,}988 \times 10^{-25}}{8{,}80 \times 10^{-7}} = 2{,}26 \times 10^{-19}\ \text{J} = 1{,}41\ \text{eV}$. Comme $1{,}41\ \text{eV} > W = 1{,}0\ \text{eV}$ : **effet photoélectrique oui** ✓ (la photodiode délivre un courant).

2. $E_{c,max} = h\nu - W = 1{,}41 - 1{,}0 = 0{,}41\ \text{eV} = 6{,}6 \times 10^{-20}\ \text{J}$. Fréquence seuil : $\nu_s = \dfrac{W}{h} = \dfrac{1{,}602 \times 10^{-19}}{6{,}626 \times 10^{-34}} = 2{,}42 \times 10^{14}\ \text{Hz}$ (soit $\lambda_s = 1{,}24\ \text{µm}$ : toute LED de $\lambda < 1{,}24\ \text{µm}$ convient).

3. $N = \dfrac{P}{E} = \dfrac{0{,}10}{2{,}26 \times 10^{-19}} = 4{,}4 \times 10^{17}\ \text{photons/s}$.

4. **Décision.** Tant que le faisceau atteint la photodiode, un courant circule : l'entrée de l'automate M221 est à l'état haut. Une caisse coupe le faisceau : plus de photons, plus de courant, l'entrée passe à l'état bas : **l'automate compte la caisse** ✓. La barrière fonctionne avec cette LED IR.

::: demonstration
**Données.** $\lambda_e = 880$ nm ; $P = 0{,}10$ W ; $W = 1{,}0$ eV = 1,602×10⁻¹⁹ J.

**On cherche.** $E$ (J et eV), $E_{c,max}$, $\nu_s$, $N$, la décision.

**Raisonnement.** Démonstration directe : $E = hc/\lambda$, comparaison à $W$, $E_{c,max} = h\nu - W$, $\nu_s = W/h$, $N = P/E$.
**Étape 1, photon.** $E = 2{,}26 \times 10^{-19}$ J = 1,41 eV > W = 1,0 eV ✓.
**Étape 2, électron.** $E_{c,max} = 0{,}41$ eV ; $\nu_s = 2{,}42 \times 10^{14}$ Hz.
**Étape 3, flux.** $N = 4{,}4 \times 10^{17}$ photons/s.

**Conclusion.** La barrière IR détecte les caisses (courant photodiode coupé quand le faisceau est interrompu). Unités : J, eV, Hz, s⁻¹ ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Photoelectric Effect » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/mod2.html)
:::

```python run
h, c, eV = 6.626e-34, 3.00e8, 1.602e-19
lam, P, W_eV = 880e-9, 0.10, 1.0
W = W_eV * eV
E = h * c / lam
print("E =", format(E, ".2e").replace(".", ","), "J =",
      format(E / eV, ".2f").replace(".", ","), "eV > W =", W_eV, "eV ?", E > W)
print("E_c,max =", format((E - W) / eV, ".2f").replace(".", ","),
      "eV ;  nu_s =", format(W / h, ".2e").replace(".", ","), "Hz")
print("N = P/E =", format(P / E, ".1e").replace(".", ","), "photons/s")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 montre la LED IR et la photodiode de part et d'autre du convoyeur de la cellule. Le panneau 2 résume : $E = 1{,}41$ eV > W = 1,0 eV (effet photoélectrique), $E_{c,max} = 0{,}41$ eV, $N = 4{,}4 \times 10^{17}$ photons/s. Quand une caisse coupe le faisceau, le courant s'annule et l'automate M221 compte la caisse ✓.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle est la relation entre énergie et longueur d'onde d'un photon ?
2. Un photon a 3,0 eV. Le métal demande 2,0 eV. Que se passe-t-il ?
3. On augmente la puissance d'une lumière sous le seuil. Obtient-on des électrons ?
4. Pourquoi un atome émet-il des raies ?
5. Un corps devient plus chaud. Comment change son maximum d'émission ?

**Solution**

1. $E = hc/\lambda$ : plus la longueur d'onde est courte, plus l'énergie est grande. À revoir : [Énergie du photon : E = hν = hc/λ](#energie-du-photon-e-h-hc).
2. Un électron est arraché, avec au plus 1,0 eV d'énergie cinétique. À revoir : [Effet photoélectrique : hν = W + E_c,max](#effet-photoelectrique-h-w-e-c-max).
3. Non. Il y a plus de photons, mais chacun reste trop faible. À revoir : [Pièges classiques](#pieges-classiques).
4. Ses niveaux d'énergie sont fixes : seuls certains écarts existent. À revoir : [Niveaux d'énergie de l'atome : ΔE = hν](#niveaux-d-energie-de-l-atome-e-h).
5. Il se déplace vers les courtes longueurs d'onde. À revoir : [Loi de Wien : λ_max·T = 2,898×10⁻³ m·K](#loi-de-wien-maxt-2-898-10-mk).

## L'essentiel

- Toute OEM se propage dans le vide à $c = 3{,}00 \times 10^{8}\ \text{m/s}$ :
  - $\boldsymbol{c = \lambda\nu \qquad \lambda = \dfrac{c}{\nu}}$
- Le photon, paquet d'énergie lumineuse :
  - $\boldsymbol{E = h\nu = \dfrac{hc}{\lambda}}$ (h = 6,626×10⁻³⁴ J·s)
- Les atomes n'échangent que des énergies quantifiées (spectres de raies) :
  - $\boldsymbol{\Delta E = h\nu = \dfrac{hc}{\lambda}}$
- Loi de Wien (rayonnement thermique) :
  - $\boldsymbol{\lambda_{max}\, T = 2{,}898 \times 10^{-3}\ \text{m·K}}$
- Effet photoélectrique (base des photodiodes) :
  - $\boldsymbol{h\nu = W + E_{c,max} \qquad \nu_s = \dfrac{W}{h}}$
- Image mentale : la lumière arrive par « grains » (photons) ; chaque grain dépose une énergie $h\nu$ ; un atome ne « mange » que les grains dont l'énergie correspond à un écart de niveaux.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Longueur d'onde d'une OEM | $\lambda = c/\nu$ | Exercice 1 |
| Énergie d'un photon | $E = h\nu = hc/\lambda$ (J ; 1 eV = 1,602×10⁻¹⁹ J) | Exercices 2, 5 |
| Raie d'un atome | $\Delta E = hc/\lambda$, $\nu = c/\lambda$ | Exemple travaillé, exercice 3 |
| Maximum du rayonnement thermique | $\lambda_{max} = 2{,}898 \times 10^{-3}/T$ | Exercice 4 |
| Effet photoélectrique | $h\nu = W + E_{c,max}$ ; seuil $\nu_s = W/h$ | Exercice 5, exercice 7 |
| Flux de photons d'une source | $N = P/E$ (photons/s) | Exercices 6, 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : photon et effet photoélectrique.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Photoelectric Effect » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/mod2.html) : effet photoélectrique, seuil et travail d'extraction.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Hydrogen energies and spectrum » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/hyde.html) : niveaux d'énergie et raies de l'hydrogène.
- [National Institute of Standards and Technology, constantes physiques fondamentales (en anglais)](https://physics.nist.gov/cuu/Constants/index.html) : constante de Planck, célérité de la lumière et charge élémentaire.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — ScienceClic (Alessandro Roussel) : le photon et la dualité onde-corpuscule](https://www.youtube.com/results?search_query=photon+dualite+onde+corpuscule+ScienceClic)
- [YouTube — énergie du photon E = hν, niveaux d'énergie, spectre de raies, terminale](https://www.youtube.com/results?search_query=photon+E=hν+niveaux+energie+raies+terminale)
- [YouTube — effet photoélectrique, travail d'extraction, fréquence seuil, terminale](https://www.youtube.com/results?search_query=effet+photoelectrique+travail+extraction+frequence+seuil+terminale)
- [YouTube — loi de Wien, rayonnement thermique, terminale](https://www.youtube.com/results?search_query=loi+de+Wien+rayonnement+thermique+terminale)
