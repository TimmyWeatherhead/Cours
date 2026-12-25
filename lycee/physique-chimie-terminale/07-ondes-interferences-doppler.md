---
id: Timmy-PHY-TLE-OINT-001
titre: Diffraction, interférences et effet Doppler
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, ondes, diffraction, interférences, fentes de Young, interfrange, effet Doppler, ultrasons]
ordre: 7
resume: Une onde de longueur d'onde λ diffractée par une fente de largeur a s'étale sur un demi-angle θ ≈ λ/a. Deux fentes de Young distantes de d produisent des interférences : interfrange i = λ·D/d et franges brillantes quand la différence de marche δ = d·x/D vaut k·λ. L'effet Doppler décale la fréquence reçue : f_r ≈ f_e·(1 + v/c) quand la source s'approche à la vitesse v, ce que le capteur à ultrasons du robot de la cellule de palettisation utilise pour mesurer distances et vitesses.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Fil rouge 3 (mouvement et interactions)** · **Vient de** : [ondes, signaux, spectres (1re)](../physique-chimie-premiere/07-ondes-signaux-spectres.md) · [interférences, diffraction (1re)](../physique-chimie-premiere/08-interferences-diffraction.md) · [satellites et trajectoires (chap. 6)](06-champ-gravitationnel-satellites.md) · **Sert à** : [ondes électromagnétiques et quantique](08-ondes-em-quantique.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Ondes et signaux » : diffraction d'une onde par une ouverture, interférences de deux ondes, interfrange, effet Doppler

**À la fin de ce cours, vous saurez :**

- calculer une longueur d'onde (exercice 1) ;
- mesurer une tache de diffraction (exercice 2) ;
- calculer un interfrange et la place d'une frange (exercices 3 et 4) ;
- calculer un décalage Doppler (exercices 5 et 6) ;
- mesurer une distance et une vitesse par ultrasons (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La diffraction : l'onde « contourne » les obstacles

Quand une onde plane de longueur d'onde $\lambda$ passe par une fente de largeur $a$ (ou un obstacle de taille $a$), elle s'étale. La tache centrale de diffraction a pour **demi-largeur angulaire** :

$$\theta \approx \frac{\lambda}{a}$$

(approximation valable si $\lambda$ est nettement plus petite que $a$ : l'angle reste petit). Plus la fente est fine, plus l'onde s'étale. Sur un écran à la distance $D$, la tache centrale a pour largeur $L = 2\lambda D/a$.

![1. Diffraction par une fente de largeur a : demi-angle θ ≈ λ/a, tache centrale de largeur L = 2λD/a sur l'écran. 2. Interférences de Young : deux fentes distantes de d, écran à D ; différence de marche δ ≈ d·x/D ; interfrange i = λD/d. 3. Franges brillantes (δ = kλ) et sombres (δ = (k+½)λ)](img/07-diffraction-young.svg)

À l'atelier GMP, le capteur à **ultrasons** du robot de la cellule de palettisation émet à $f = 40\ \text{kHz}$. Dans l'air ($c = 343\ \text{m/s}$), la longueur d'onde vaut $\lambda = c/f = 8{,}6\ \text{mm}$ : le capteur ne distingue pas les détails plus petits que cette longueur.

::: facile
Une onde contourne les petits obstacles.
Plus la fente est fine, plus l'onde s'étale.
2 fentes créent des franges régulières.
L'écart des franges vaut i = λ·D/d.
Une source qui s'approche change de fréquence : c'est Doppler.
:::

## Les interférences de Young et l'effet Doppler

Deux fentes de Young éclairées par une même source (laser) produisent deux ondes cohérentes qui interfèrent. Là où la **différence de marche** $\delta = S_2P - S_1P$ vaut un multiple entier de $\lambda$, l'amplitude s'additionne (frange brillante). Là où $\delta = (k + \frac{1}{2})\lambda$, les ondes s'annulent (frange sombre). L'**interfrange** $i$ (distance entre deux franges brillantes consécutives) vaut $i = \lambda D/d$.

L'**effet Doppler** décale la fréquence perçue quand l'émetteur et le récepteur se rapprochent ou s'éloignent : pour une source qui s'approche à la vitesse $v$ (petite devant $c$), $f_r \approx f_e\left(1 + \dfrac{v}{c}\right)$.

::: facile
2 fentes proches envoient 2 ondes.
Sur l'écran, ces ondes s'ajoutent ou se compensent.
On voit des bandes claires et des bandes sombres.
L'effet Doppler concerne une source en mouvement.
Le son paraît plus aigu quand elle approche.
:::

> **À retenir** : diffraction $\theta \approx \lambda/a$ ; interférences $i = \lambda D/d$ avec $\delta \approx d\,x/D$ ; Doppler $f_r \approx f_e (1 + v/c)$ (source qui s'approche) ; longueur d'onde $\lambda = c/f$.

# Les formules

## Longueur d'onde : λ = c/f

$$\lambda = \frac{c}{f}$$

**Ce que cela représente.**

- **Données.** La célérité $c$ de l'onde dans le milieu (m/s) et sa fréquence $f$ (Hz).
- **Résultat.** $\lambda$ en mètres.
- **Interprétation.** Dans l'air, les ultrasons à 40 kHz ont $\lambda = 343/40\,000 = 8{,}6\ \text{mm}$ ; la lumière à 500 THz a $\lambda = 600$ nm dans le vide.
- **Unités.** (m/s)/s⁻¹ = m ✓.

## Diffraction : θ ≈ λ/a et L = 2λD/a

$$\theta \approx \frac{\lambda}{a} \qquad L = 2\,\frac{\lambda D}{a} = 2\theta D$$

**Ce que cela représente.**

- **Données.** La largeur $a$ de la fente (m), la longueur d'onde $\lambda$ (m), la distance $D$ fente-écran (m).
- **Résultat.** Le demi-angle $\theta$ (rad, petit) et la largeur $L$ de la tache centrale (m).
- **Interprétation.** $\theta \approx \lambda/a$ n'est valable que si l'angle est petit, donc si $\lambda$ est nettement plus petite que $a$. Quand $a$ devient très grande devant $\lambda$, l'angle est presque nul : l'onde passe en ligne droite.
- **Unités.** m/m = rad ✓ ; m × m/m = m ✓.

::: demonstration La largeur de la tache de diffraction
**Données.** Fente de largeur $a$, onde de longueur d'onde $\lambda$, écran à la distance $D$.

**On cherche.** La largeur $L$ de la tache centrale.

**Raisonnement.** Démonstration directe : les minima de diffraction sont à $\sin\theta_k = k\lambda/a$ ; le premier minimum ($k = 1$) limite la tache centrale.
**Étape 1, premier minimum.** $\sin\theta_1 = \lambda/a$, et pour les petits angles $\theta_1 \approx \lambda/a$.

:::: calcul De θ₁ à la largeur L
- [4] La tache centrale va de $-\theta_1$ à $+\theta_1$, soit une largeur angulaire $2\theta_1$.
- [3] Sur l'écran à la distance $D$ : $L = 2\theta_1 D$.
- [2] Avec $\theta_1 \approx \lambda/a$ : $L = 2\lambda D/a$.
- [1] $L = \dfrac{2\lambda D}{a}$.
::::

**Conclusion.** $L = 2\lambda D/a$ (unité : m ✓), directement proportionnelle à $\lambda$ et à $D$, inversement proportionnelle à $a$.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Fraunhofer Single Slit Diffraction » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/sinslit.html)
:::

## Interférences de Young : δ ≈ d·x/D et i = λD/d

Pour deux fentes $S_1$, $S_2$ distantes de $d$, un point $P$ de l'écran situé à l'abscisse $x$ (petite devant $D$) :

$$\delta = S_2P - S_1P \approx \frac{d\,x}{D} \qquad \text{et} \qquad i = \frac{\lambda D}{d}$$

**Ce que cela représente.**

- **Données.** La distance $d$ entre les fentes (m), la distance $D$ fentes-écran (m), la longueur d'onde $\lambda$ (m), l'abscisse $x$ sur l'écran (m).
- **Résultat.** La différence de marche $\delta$ (m) ; franges brillantes si $\delta = k\lambda$, sombres si $\delta = (k + \frac{1}{2})\lambda$. L'interfrange $i$ (m) est la distance entre deux brillantes consécutives : $x_k = k\,i$.
- **Interprétation.** L'intensité sur l'écran vaut $I(x) = I_{max}\cos^2\!\left(\pi \dfrac{d\,x}{\lambda D}\right)$ : des franges régulières, de période spatiale $i$.
- **Unités.** m·m/m = m ✓.

## Effet Doppler : f_r ≈ f_e·(1 + v/c)

Pour une source qui s'approche d'un récepteur fixe à la vitesse $v$ (avec $v \ll c$) :

$$f_r = f_e\,\frac{c}{c - v} \approx f_e\left(1 + \frac{v}{c}\right) \qquad \text{donc} \qquad \frac{\Delta f}{f_e} = \frac{f_r - f_e}{f_e} \approx \frac{v}{c}$$

**Ce que cela représente.**

- **Données.** La fréquence émise $f_e$ (Hz), la célérité $c$ (m/s), la vitesse d'approche $v$ (m/s).
- **Résultat.** La fréquence reçue $f_r > f_e$ (source qui s'approche) ; $f_r < f_e$ si elle s'éloigne. Le décalage relatif $\Delta f/f_e \approx v/c$.
- **Interprétation.** C'est le « ton plus aigu » d'une sirène qui approche. Les radar et capteurs à ultrasons mesurent $v$ par $\Delta f$.
- **Unités.** Hz ✓ ; v/c sans unité ✓.

::: demonstration Le décalage Doppler relatif vaut v/c
**Données.** Source s'approchant à $v$, fréquence $f_e$, célérité $c$ ($v \ll c$).

**On cherche.** $\Delta f/f_e$.

**Raisonnement.** Démonstration directe : la source émet des fronts d'onde espacés de $\lambda_e = c/f_e$ ; pendant une période $T_e = 1/f_e$, la source avance de $v T_e$, donc la longueur d'onde reçue vaut $\lambda_r = \lambda_e - v T_e$.
**Étape 1, longueur d'onde reçue.** $\lambda_r = \dfrac{c - v}{f_e}$.

:::: calcul De λ_r au décalage relatif
- [4] $f_r = \dfrac{c}{\lambda_r} = f_e \dfrac{c}{c - v}$.
- [3] $\dfrac{f_r}{f_e} = \dfrac{1}{1 - v/c} \approx 1 + \dfrac{v}{c}$ (car $v \ll c$).
- [2] $\Delta f = f_r - f_e \approx f_e \dfrac{v}{c}$.
- [1] $\dfrac{\Delta f}{f_e} \approx \dfrac{v}{c}$.
::::

**Conclusion.** $\Delta f/f_e \approx v/c$ : le décalage relatif ne dépend que du rapport des vitesses (sans unité ✓).

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Fraunhofer Single Slit Diffraction » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/sinslit.html)
:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\lambda$ | longueur d'onde (m) | ultrasons 40 kHz dans l'air : 8,6 mm |
| $c$ | célérité de l'onde (m/s) | son dans l'air : 343 m/s ; lumière : 3,00×10⁸ m/s |
| $f$ | fréquence (Hz = s⁻¹) | capteur ultrasons : 40 kHz = 4,0×10⁴ Hz |
| $a$ | largeur de la fente (m) | fente de 0,10 mm |
| $d$, $D$ | distance des fentes, distance écran (m) | d = 0,20 mm, D = 2,00 m |
| $i$ | interfrange (m) | i = 6,33 mm |
| $v$ | vitesse source-récepteur (m/s) | pièce à 0,50 m/s : Δf = 58 Hz à 40 kHz |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). L'unité dérivée de ce chapitre est le **hertz** : $1\ \text{Hz} = 1\ \text{s}^{-1}$. Le kilomètre par heure et le kilohertz ne sont pas des unités SI : $1\ \text{km/h} = 0{,}278\ \text{m/s}$ et $1\ \text{kHz} = 10^{3}\ \text{Hz}$ et $1\ \text{mm} = 10^{-3}\ \text{m}$.

**Exemple — le capteur à ultrasons du robot de la cellule de palettisation.** Le robot (cellule : convoyeur 48 W, automate M221) détecte la présence d'une caisse par ultrasons : $f_e = 40\ \text{kHz}$, $c = 343\ \text{m/s}$ dans l'air. On convertit **avant** de calculer : $f_e = 40 \times 10^{3}\ \text{Hz} = 4{,}0 \times 10^{4}\ \text{s}^{-1}$. Longueur d'onde :

$$\lambda = \frac{c}{f_e} = \frac{343}{4{,}0 \times 10^{4}} = 8{,}6 \times 10^{-3}\ \text{m} = 8{,}6\ \text{mm}$$

La caisse s'approche à $v = 3{,}6\ \text{km/h}$ : on convertit, $v = 3{,}6/3{,}6 = 1{,}0\ \text{m/s}$. Décalage Doppler :

$$\Delta f \approx f_e \frac{v}{c} = 4{,}0 \times 10^{4} \times \frac{1{,}0}{343} = 117\ \text{Hz}$$

**Vérification** : $f_r = f_e(1 + v/c) = 4{,}0 \times 10^{4} \times 1{,}00292 = 40\,117$ Hz, donc $\Delta f = 117$ Hz ✓ (cohérent).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\lambda = c/f$ | $c$ en m/s, $f$ en Hz = s⁻¹ | (m/s)/(s⁻¹) = m ✓ |
| $\theta \approx \lambda/a$ | $\lambda$, $a$ en m | m/m = rad (petit angle) ✓ |
| $L = 2\lambda D/a$ | $\lambda$, $a$, $D$ en m | m·m/m = m ✓ |
| $\delta \approx d\,x/D$ ; $i = \lambda D/d$ | toutes en m | m·m/m = m ✓ |
| $f_r = f_e\,c/(c-v)$ | $c$, $v$ en m/s, $f$ en Hz | rapport de vitesses sans unité × Hz = Hz ✓ |
| $\Delta f/f_e \approx v/c$ | $v$, $c$ en m/s | sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $\lambda = c/f$, la fréquence doit être en hertz (40 kHz = 4,0×10⁴ Hz, convertir **avant**). Dans $v/c$, la vitesse en m/s (3,6 km/h = 1,0 m/s). Le millimètre vaut 10⁻³ m.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ondes et spectres<br/>(1re)"] --> B["Diffraction<br/>θ ≈ λ/a"]
    A --> C["Interférences<br/>i = λD/d"]
    B --> D["Effet Doppler<br/>Δf/f ≈ v/c"]
    C --> D
    D --> E["Ondes EM et photon<br/>(chap. 8)"]
    C --> F["Capteur ultrasons<br/>du robot (atelier)"]
```

En première, vous avez défini l'[onde et le spectre](../physique-chimie-premiere/07-ondes-signaux-spectres.md) et vu les [interférences et la diffraction](../physique-chimie-premiere/08-interferences-diffraction.md). Ce chapitre donne les formules quantitatives (interfrange, Doppler) et les applique au capteur à ultrasons du robot.

Ce cours sert au [chapitre 8](08-ondes-em-quantique.md) : la lumière est une onde électromagnétique de célérité $c = 3{,}00 \times 10^{8}\ \text{m/s}$, et l'effet Doppler s'y applique aussi (spectroscopie, radar).

# Exemple travaillé

**Régler le banc de Young de l'atelier.** Un laser hélium-néon ($\lambda = 633\ \text{nm}$) éclaire deux fentes distantes de $d = 0{,}20\ \text{mm}$ ; l'écran est à $D = 2{,}00\ \text{m}$. Calculer l'interfrange $i$ et la position de la 3e frange brillante. On remplace le laser par un laser vert ($\lambda = 532\ \text{nm}$) : que devient $i$ ?

![1. Schéma de Young : fentes S₁S₂ (d = 0,20 mm), écran à D = 2,00 m, franges d'interfrange i = λD/d = 6,33 mm ; 3e frange brillante à x₃ = 3i = 19,0 mm. 2. Courbe d'intensité I(x) = I_max·cos²(πdx/(λD)) avec les franges espacées de i = 6,33 mm](img/07-exemple-young.svg)

**Étape 1, convertir les unités.** $\lambda = 633\ \text{nm} = 6{,}33 \times 10^{-7}\ \text{m}$ ; $d = 0{,}20\ \text{mm} = 2{,}0 \times 10^{-4}\ \text{m}$.

**Étape 2, l'interfrange.**

$$i = \frac{\lambda D}{d} = \frac{6{,}33 \times 10^{-7} \times 2{,}00}{2{,}0 \times 10^{-4}} = 6{,}33 \times 10^{-3}\ \text{m} = 6{,}33\ \text{mm}$$

**Étape 3, la 3e frange brillante.** Les brillantes sont à $x_k = k\,i$ : $x_3 = 3 \times 6{,}33 = 19{,}0\ \text{mm}$.

**Étape 4, laser vert.** $i' = \dfrac{5{,}32 \times 10^{-7} \times 2{,}00}{2{,}0 \times 10^{-4}} = 5{,}32 \times 10^{-3}\ \text{m} = 5{,}32\ \text{mm}$ : les franges se resserrent (i proportionnel à λ) ✓.

**Étape 5, vérifier.** $\delta(x_3) = d x_3/D = 2{,}0 \times 10^{-4} \times 19{,}0 \times 10^{-3}/2{,}00 = 1{,}90 \times 10^{-6}\ \text{m} = 3\lambda$ ✓ (k = 3).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam_nm, d_mm, D = 633e-9, 0.20e-3, 2.00
i = lam_nm * D / d_mm
print("i = lambda.D/d =", fr(i * 1000, 2), "mm ;  x_3 = 3i =",
      fr(3 * i * 1000, 1), "mm")
print("verif : delta(x3) = d.x3/D =",
      format(d_mm * 3 * i / D / lam_nm, ".1f").replace(".", ","), "lambda")
lam_vert = 532e-9
print("laser vert 532 nm : i' =", fr(lam_vert * D / d_mm * 1000, 2),
      "mm (franges resserrees)")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 2 montre la courbe $I(x)$ en cos² avec des franges espacées de $i = 6{,}33$ mm ; la 3e frange brillante se lit à $x_3 = 19{,}0$ mm ✓, et $\delta(x_3) = d x_3/D = 3\lambda$ ✓.

# Pièges classiques

> **Piège classique** : confondre interfrange $i$ et position des franges. L'interfrange est l'écart entre deux brillantes consécutives ; la $k$-ième brillante est à $x_k = k\,i$. **Détection** : la frange centrale brillante est à $x = 0$ ($k = 0$), pas à $x = i$.

> **Piège n°2** : oublier de convertir nm, mm, kHz en unités SI avant le calcul. Avec $\lambda = 633$ (au lieu de 633×10⁻⁹ m), on trouverait $i = 6{,}33 \times 10^{6}$ m. **Détection** : écrire $633\ \text{nm} = 6{,}33 \times 10^{-7}\ \text{m}$, $0{,}20\ \text{mm} = 2{,}0 \times 10^{-4}\ \text{m}$ avant toute formule.

> **Piège n°3** : appliquer Doppler avec la mauvaise célérité ou oublier le signe. Pour une source qui s'approche, $f_r > f_e$ ; pour une source qui s'éloigne, $f_r = f_e\,c/(c+v) < f_e$. **Détection** : le son d'une sirène qui approche est plus aigu. Vérifier que $\Delta f$ a le bon signe, et utiliser $c$ du milieu (343 m/s dans l'air, pas 3×10⁸ m/s pour du son).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Longueur d'onde d'un ultrason

**Difficulté : 1/5**

Un capteur à ultrasons émet à $f = 40\ \text{kHz}$ dans l'air ($c = 343\ \text{m/s}$). Calculer la longueur d'onde $\lambda$ en mètres, puis en millimètres.

**Solution**

$$\lambda = \frac{c}{f} = \frac{343}{40 \times 10^{3}} = 8{,}6 \times 10^{-3}\ \text{m} = 8{,}6\ \text{mm}$$

::: demonstration
**Données.** $f = 40$ kHz = 4,0×10⁴ Hz ; $c = 343$ m/s.

**On cherche.** $\lambda$.

**Raisonnement.** Démonstration directe : $\lambda = c/f$, conversion kHz → Hz avant.

**Conclusion.** $\lambda = 8{,}6 \times 10^{-3}$ m = 8,6 mm. Unité : m ✓.
:::

```python run
c, f = 343.0, 40e3
lam = c / f
print("lambda = c/f =", format(lam, ".2e").replace(".", ","), "m =",
      format(lam * 1000, ".1f").replace(".", ","), "mm")
```

## Exercice 2 — Diffraction par une fente

**Difficulté : 2/5**

Un laser rouge ($\lambda = 633\ \text{nm}$) passe par une fente de largeur $a = 0{,}10\ \text{mm}$ ; l'écran est à $D = 1{,}50\ \text{m}$. Calculer le demi-angle $\theta$ (en rad, puis en degrés) et la largeur $L$ de la tache centrale.

**Solution**

$\lambda = 6{,}33 \times 10^{-7}\ \text{m}$ ; $a = 1{,}0 \times 10^{-4}\ \text{m}$.

$$\theta \approx \frac{\lambda}{a} = \frac{6{,}33 \times 10^{-7}}{1{,}0 \times 10^{-4}} = 6{,}33 \times 10^{-3}\ \text{rad} = 0{,}363^{\circ}$$

$$L = 2\theta D = 2 \times 6{,}33 \times 10^{-3} \times 1{,}50 = 1{,}90 \times 10^{-2}\ \text{m} = 1{,}90\ \text{cm}$$

::: demonstration
**Données.** $\lambda = 633$ nm ; $a = 0,10$ mm ; $D = 1,50$ m.

**On cherche.** $\theta$ et $L$.

**Raisonnement.** Démonstration directe : $\theta \approx \lambda/a$, $L = 2\theta D$, conversions nm/mm → m avant.

**Conclusion.** $\theta = 6{,}33 \times 10^{-3}$ rad = 0,363° ; $L = 1{,}90$ cm. Unités : rad, m ✓.
:::

```python run
import math
lam, a, D = 633e-9, 0.10e-3, 1.50
theta = lam / a
print("theta =", format(theta, ".2e").replace(".", ","), "rad =",
      format(math.degrees(theta), ".3f").replace(".", ","), "deg")
print("L = 2.theta.D =", format(2 * theta * D * 100, ".2f").replace(".", ","),
      "cm")
```

## Exercice 3 — Interfrange de Young

**Difficulté : 3/5**

Fentes de Young : $d = 0{,}50\ \text{mm}$, $D = 3{,}0\ \text{m}$, laser vert $\lambda = 532\ \text{nm}$. Calculer $i$, la position de la 5e frange brillante, et la position de la 2e frange sombre.

**Solution**

$$i = \frac{\lambda D}{d} = \frac{5{,}32 \times 10^{-7} \times 3{,}0}{5{,}0 \times 10^{-4}} = 3{,}19 \times 10^{-3}\ \text{m} = 3{,}19\ \text{mm}$$

- 5e brillante : $x_5 = 5i = 16{,}0\ \text{mm}$.
- 2e sombre : les sombres sont à $\delta = (k + \frac{1}{2})\lambda$, donc $x = (k + \frac{1}{2}) i$ ; la 2e sombre ($k = 1$) : $x = 1{,}5 i = 4{,}79\ \text{mm}$.

::: demonstration
**Données.** $d = 0{,}50$ mm ; $D = 3{,}0$ m ; $\lambda = 532$ nm.

**On cherche.** $i$, $x_5$ (brillante), $x$ de la 2e sombre.

**Raisonnement.** Démonstration directe : $i = \lambda D/d$ ; brillantes à $x_k = k i$ ; sombres à $x = (k + \frac{1}{2})i$.

**Conclusion.** $i = 3{,}19$ mm ; $x_5 = 16{,}0$ mm ; 2e sombre à 4,79 mm. Unités : m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

lam, d, D = 532e-9, 0.50e-3, 3.0
i = lam * D / d
print("i =", fr(i * 1000, 2), "mm ;  x5 = 5i =", fr(5 * i * 1000, 1),
      "mm ;  2e sombre = 1,5i =", fr(1.5 * i * 1000, 2), "mm")
```

## Exercice 4 — Condition d'interférence et intensité

**Difficulté : 3/5**

Sur le montage de l'exercice 3, on relève l'intensité en $x = 6{,}38\ \text{mm}$.

1. Calculer la différence de marche $\delta = d\,x/D$. Est-ce une frange brillante ou sombre ?
2. Rappeler l'expression de $I(x)$ et calculer $I/I_{max}$ en ce point.

**Solution**

1. $\delta = \dfrac{d\,x}{D} = \dfrac{5{,}0 \times 10^{-4} \times 6{,}38 \times 10^{-3}}{3{,}0} = 1{,}063 \times 10^{-6}\ \text{m} = 2{,}00\,\lambda$ (car $\lambda = 5{,}32 \times 10^{-7}$ m). Donc $\delta = 2\lambda$ : **frange brillante** ($k = 2$) ✓.

2. $I(x) = I_{max}\cos^2\!\left(\pi \dfrac{\delta}{\lambda}\right) = I_{max}\cos^2(2\pi) = I_{max}$ : $I/I_{max} = 1$ ✓ (cohérent avec « brillante »).

::: demonstration
**Données.** $x = 6{,}38$ mm ; $d = 0{,}50$ mm ; $D = 3{,}0$ m ; $\lambda = 532$ nm.

**On cherche.** $\delta$ et $I/I_{max}$.

**Raisonnement.** Démonstration directe : $\delta = dx/D$, condition $\delta = k\lambda$, $I = I_{max}\cos^2(\pi\delta/\lambda)$.

**Conclusion.** $\delta = 2\lambda$ : brillante ; $I/I_{max} = 1$.
:::

```python run
import math
lam, d, D, x = 532e-9, 0.50e-3, 3.0, 6.38e-3
delta = d * x / D
k = delta / lam
I = math.cos(math.pi * delta / lam) ** 2
print("delta =", format(delta, ".3e").replace(".", ","), "m =",
      format(k, ".2f").replace(".", ","), "lambda")
print("I/I_max = cos^2(pi.delta/lambda) =", format(I, ".3f").replace(".", ","))
```

## Exercice 5 — Doppler : chariot qui s'approche du capteur

**Difficulté : 4/5**

Le capteur à ultrasons du robot de la cellule de palettisation émet $f_e = 40\ \text{kHz}$. Un chariot automoteur s'approche du capteur à $v = 18\ \text{km/h}$ (réflexion sur le chariot, aller-retour). Calculer la fréquence reçue après réflexion (on applique deux fois le décalage, car le chariot se comporte comme un récepteur puis un réémetteur en mouvement).

**Solution**

$v = 18/3{,}6 = 5{,}0\ \text{m/s}$. Premier décalage (capteur fixe, chariot récepteur qui s'approche) : $f_1 = f_e \dfrac{c + v}{c} = f_e(1 + v/c)$. Le chariot réémet à $f_1$ en s'approchant du capteur fixe : $f_r = f_1 \dfrac{c}{c - v} = f_e \dfrac{c + v}{c - v}$.

$$f_r = 40\,000 \times \frac{343 + 5{,}0}{343 - 5{,}0} = 40\,000 \times \frac{348}{338} = 41\,183\ \text{Hz}$$

$$\Delta f = f_r - f_e = 1\,183\ \text{Hz} \approx 1{,}18\ \text{kHz}$$

Approximation : $\Delta f \approx 2 f_e v/c = 2 \times 40\,000 \times 5/343 = 1\,166$ Hz ✓ (les deux formules coïncident à 1,3 % près).

::: demonstration
**Données.** $f_e = 40$ kHz ; $v = 18$ km/h = 5,0 m/s ; $c = 343$ m/s ; aller-retour.

**On cherche.** $f_r$ et $\Delta f$.

**Raisonnement.** Démonstration directe : double effet Doppler (réflexion), $f_r = f_e (c+v)/(c-v) \approx f_e(1 + 2v/c)$.

**Conclusion.** $f_r = 4{,}118 \times 10^{4}$ Hz ; $\Delta f \approx 1{,}18 \times 10^{3}$ Hz. Unités : Hz ✓.
:::

```python run
fe, c, v = 40e3, 343.0, 18 / 3.6
f_r = fe * (c + v) / (c - v)
print("v =", v, "m/s ;  f_r = fe.(c+v)/(c-v) =",
      format(f_r, ".0f").replace(".", ","), "Hz")
print("Delta f =", format(f_r - fe, ".0f").replace(".", ","),
      "Hz ;  approx 2.fe.v/c =",
      format(2 * fe * v / c, ".0f").replace(".", ","), "Hz")
```

## Exercice 6 — Doppler avec conversions SI (radar du convoyeur)

**Difficulté : 4/5**

Un radar de proximité du convoyeur de la cellule de palettisation émet des ondes électromagnétiques à $f_e = 24\ \text{GHz}$. Une caisse roule vers lui à $v = 2{,}0\ \text{m/s}$. Calculer $\Delta f/f_e$ et $\Delta f$, sachant que pour les ondes EM, $c = 3{,}00 \times 10^{8}\ \text{m/s}$.

**Solution**

$$\frac{\Delta f}{f_e} \approx \frac{v}{c} = \frac{2{,}0}{3{,}00 \times 10^{8}} = 6{,}7 \times 10^{-9}$$

$$\Delta f = f_e \times 6{,}7 \times 10^{-9} = 24 \times 10^{9} \times 6{,}7 \times 10^{-9} = 160\ \text{Hz}$$

(Aller simple ; en réflexion aller-retour, $\Delta f \approx 320$ Hz.)

::: demonstration
**Données.** $f_e = 24$ GHz = 2,4×10¹⁰ Hz ; $v = 2,0$ m/s ; $c = 3,00×10⁸ m/s (ondes EM).

**On cherche.** $\Delta f/f_e$ et $\Delta f$.

**Raisonnement.** Démonstration directe : Doppler $\Delta f/f_e \approx v/c$, conversion GHz → Hz avant.

**Conclusion.** $\Delta f/f_e = 6{,}7 \times 10^{-9}$ ; $\Delta f = 160$ Hz (aller simple). Unités : sans unité, Hz ✓.
:::

```python run
fe, c, v = 24e9, 3.00e8, 2.0
print("Delta f/f_e = v/c =", format(v / c, ".1e").replace(".", ","))
print("Delta f =", format(fe * v / c, ".0f").replace(".", ","),
      "Hz (aller simple ; x2 en réflexion)")
```

## Exercice 7 — Mesurer distance et vitesse des caisses de la cellule de palettisation par ultrasons (exercice pivot : capteur à ultrasons en atelier)

**Difficulté : 5/5**

Le robot à ventouses de la cellule de palettisation (convoyeur 48 W, automate M221) est équipé d'un capteur à ultrasons. Il émet des salves à $f_e = 40\ \text{kHz}$ ($c = 343\ \text{m/s}$ dans l'air) et mesure l'écho réfléchi par la caisse. Un aller-retour dure $\Delta t = 5{,}83\ \text{ms}$ et la fréquence de l'écho vaut $f_r = 40{,}35\ \text{kHz}$.

![1. La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) et son capteur à ultrasons 40 kHz vers la caisse. 2. Le bilan : aller-retour Δt = 5,83 ms → d = c·Δt/2 = 1,00 m ; écho à f_r = 40,35 kHz → v = c·Δf/(2f_e) = 1,50 m/s (caisse qui s'approche) ; λ = 8,6 mm ; décision : le robot peut saisir la caisse à d = 1,00 m](img/07-pivot-ultrasons.svg)

**Rappel.** La longueur d'onde $\lambda = c/f$ et la diffraction ont été vues dans ce chapitre. Les interférences et l'interfrange dans le [cours de 1re](../physique-chimie-premiere/08-interferences-diffraction.md) ; l'effet Doppler pour la lumière (ondes EM) au [chapitre 8](08-ondes-em-quantique.md).

1. Calculer la longueur d'onde $\lambda$ des ultrasons émis.
2. En déduire la distance $d$ entre le capteur et la caisse ($d = c\,\Delta t/2$).
3. En déduire la vitesse $v$ de la caisse (caisse qui s'approche) : $\Delta f \approx 2 f_e v/c$.
4. Décision : le robot ne saisit que si $d \leq 1{,}05\ \text{m}$ ET la caisse s'approche ($v > 0$). Peut-il saisir ?

**Solution**

1. $\lambda = \dfrac{c}{f_e} = \dfrac{343}{4{,}0 \times 10^{4}} = 8{,}6 \times 10^{-3}\ \text{m} = 8{,}6\ \text{mm}$.

2. $d = \dfrac{c\,\Delta t}{2} = \dfrac{343 \times 5{,}83 \times 10^{-3}}{2} = \dfrac{2{,}000}{2} = 1{,}00\ \text{m}$.

3. $\Delta f = f_r - f_e = 40\,350 - 40\,000 = 350\ \text{Hz}$ ; d'où :

$$v = \frac{c\,\Delta f}{2 f_e} = \frac{343 \times 350}{2 \times 4{,}0 \times 10^{4}} = \frac{1{,}20 \times 10^{5}}{8{,}0 \times 10^{4}} = 1{,}50\ \text{m/s}$$

*Vérification croisée* : avec $f_r = f_e(c+v)/(c-v)$ exact : $40\,350/40\,000 = 1{,}00875 = (343+v)/(343-v)$ → $343 + v = 1{,}00875(343 - v)$ → $v(2{,}00875) = 343 \times 0{,}00875$ → $v = 1{,}50\ \text{m/s}$ ✓ (l'approximation coïncide ici).

4. **Décision** : $d = 1{,}00\ \text{m} \leq 1{,}05\ \text{m}$ ✓ et $v = 1{,}50\ \text{m/s} > 0$ (la caisse s'approche, $f_r > f_e$) ✓ : **le robot peut saisir la caisse**.

::: demonstration
**Données.** $f_e = 40$ kHz ; $\Delta t = 5{,}83$ ms ; $f_r = 40{,}35$ kHz ; $c = 343$ m/s.

**On cherche.** $\lambda$, $d$, $v$, décision.

**Raisonnement.** Démonstration directe : $\lambda = c/f_e$ ; écho $d = c\Delta t/2$ ; double Doppler $\Delta f \approx 2 f_e v/c$ (caisse qui s'approche, aller-retour).
**Étape 1, longueur d'onde.** $\lambda = 8{,}6$ mm.
**Étape 2, distance.** $d = 343 \times 5{,}83 \times 10^{-3}/2 = 1{,}00$ m.
**Étape 3, vitesse.** $\Delta f = 350$ Hz → $v = c\Delta f/(2f_e) = 1{,}50$ m/s.

**Conclusion.** $d = 1{,}00$ m ≤ 1,05 m et $v > 0$ : saisie autorisée. Unités : m, m/s, Hz ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Fraunhofer Single Slit Diffraction » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/sinslit.html)
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

fe, c = 40e3, 343.0
dt_ms, f_r = 5.83e-3, 40.35e3
lam = c / fe
d = c * dt_ms / 2
df = f_r - fe
v = c * df / (2 * fe)
print("lambda =", fr(lam * 1000, 1), "mm ;  d = c.dt/2 =", fr(d, 2), "m")
print("Delta f =", format(df, ".0f").replace(".", ","),
      "Hz ;  v = c.df/(2fe) =", fr(v, 2), "m/s")
print("saisie autorisee :", d <= 1.05 and v > 0)
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 montre le capteur du robot et la caisse. Le panneau 2 résume : $\Delta t = 5{,}83$ ms donne $d = 1{,}00$ m ✓, $f_r = 40{,}35$ kHz donne $\Delta f = 350$ Hz et $v = 1{,}50$ m/s (caisse qui s'approche, fréquence reçue plus aiguë) : la saisie est autorisée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que se passe-t-il quand la fente devient plus fine ?
2. À quelle condition une frange est-elle brillante ?
3. L'écran est placé deux fois plus loin. Que devient l'interfrange ?
4. Une source sonore s'éloigne. Le son paraît-il plus grave ou plus aigu ?
5. Pourquoi faut-il un facteur 2 dans une mesure par écho ?

**Solution**

1. La tache centrale s'élargit : $\theta \approx \lambda/a$. À revoir : [La diffraction : l'onde « contourne » les obstacles](#la-diffraction-l-onde-contourne-les-obstacles).
2. La différence de marche est un multiple entier de la longueur d'onde. À revoir : [Les interférences de Young et l'effet Doppler](#les-interferences-de-young-et-l-effet-doppler).
3. Il double : $i = \lambda D/d$. À revoir : [Interférences de Young : δ ≈ d·x/D et i = λD/d](#interferences-de-young-d-x-d-et-i-d-d).
4. Plus grave : la fréquence reçue est plus petite. À revoir : [Effet Doppler : f_r ≈ f_e·(1 + v/c)](#effet-doppler-f-r-f-e-1-v-c).
5. L'onde fait l'aller et le retour, et chaque trajet ajoute un décalage. À revoir : [Exercice 7 — Mesurer distance et vitesse des caisses de la cellule de palettisation par ultrasons (exercice pivot : capteur à ultrasons en atelier)](#exercice-7-mesurer-distance-et-vitesse-des-caisses-de-la-cellule-de-palettisation-par-ultrasons-exercice-pivot-capteur-a-ultrasons-en-atelier).

## L'essentiel

- Longueur d'onde d'une onde périodique :
  - $\boldsymbol{\lambda = \dfrac{c}{f}}$ (m, avec $f$ en Hz)
- Diffraction par une fente de largeur $a$ :
  - $\boldsymbol{\theta \approx \dfrac{\lambda}{a} \qquad L = \dfrac{2\lambda D}{a}}$
- Interférences de Young (fentes distantes de $d$, écran à $D$) :
  - $\boldsymbol{\delta \approx \dfrac{d\,x}{D} \qquad i = \dfrac{\lambda D}{d} \qquad I = I_{max}\cos^2\!\left(\pi\dfrac{\delta}{\lambda}\right)}$ (brillantes si $\delta = k\lambda$)
- Effet Doppler (source qui s'approche à $v$) :
  - $\boldsymbol{f_r = f_e\,\dfrac{c}{c-v} \approx f_e\left(1 + \dfrac{v}{c}\right) \qquad \dfrac{\Delta f}{f_e} \approx \dfrac{v}{c}}$ (× 2 en réflexion aller-retour)
- Image mentale : une onde qui passe une fente fine « s'épanouit » ; deux ondes cohérentes dessinent des franges régulières ; une source qui approche « compresse » les fronts d'onde, d'où un son plus aigu.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Longueur d'onde d'une onde | $\lambda = c/f$ (f en Hz) | Exercice 1 |
| Taille de la tache de diffraction | $\theta \approx \lambda/a$, $L = 2\lambda D/a$ | Exercice 2 |
| Interfrange de Young | $i = \lambda D/d$ ; brillantes à $x_k = k i$ | Exemple travaillé, exercice 3 |
| Brillante ou sombre en un point | $\delta = dx/D$ ; brillante si $\delta = k\lambda$ | Exercice 4 |
| Vitesse par Doppler | $\Delta f/f_e \approx v/c$ (× 2 en écho) | Exercices 5, 6, 7 |
| Distance par écho ultrasons | $d = c\,\Delta t/2$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : diffraction, interférences et effet Doppler.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Fraunhofer Single Slit Diffraction » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/sinslit.html) : diffraction par une fente.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Slit Interference » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/phyopt/slits.html) : interférences de deux fentes.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « The Doppler Effect for Sound » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/dopp.html) : effet Doppler pour le son.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Dianna Cowern (Physics Girl) : interférences et diffraction de la lumière](https://www.youtube.com/results?search_query=interferences+diffraction+lumiere+Physics+Girl+fentes+Young)
- [YouTube — fentes de Young, interfrange i = λD/d, terminale](https://www.youtube.com/results?search_query=fentes+de+Young+interfrange+lambda+D+d+terminale)
- [YouTube — effet Doppler, fréquence reçue, terminale](https://www.youtube.com/results?search_query=effet+Doppler+frequence+recue+terminale+physique)
- [YouTube — ultrasons, mesure de distance par écho, contrôle non destructif](https://www.youtube.com/results?search_query=ultrasons+mesure+distance+echo+controle+non+destructif)
