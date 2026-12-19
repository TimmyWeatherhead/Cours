---
id: Timmy-PHY-3EM-OND-006
titre: Ondes, signaux et lumière
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, onde, signal, lumière, vitesse c, fréquence, longueur d'onde, spectre]
ordre: 6
resume: Une onde transporte de l'énergie sans déplacer de matière : le son, la houle, la lumière. La lumière est une onde électromagnétique qui se propage dans le vide à c = 3,0 × 10⁸ m/s. Toute onde périodique a une fréquence f et une longueur d'onde λ, liées par c = λ·f. Le spectre de la lumière visible va du violet (400 nm) au rouge (800 nm).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [circuits électriques](05-circuits-electriques-loi-ohm.md) (ondes électromagnétiques) · **Sert à** : [signaux et codage de l'information](../technologie-3eme/07-signaux-codage-information.md), [objets communicants](../technologie-3eme/08-objets-communicants-iot.md) (Wi-Fi, Li-Fi) → ondes et signaux (1re/tle)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · des signaux pour observer et communiquer : signaux lumineux et sonores, vitesse de propagation, notion de fréquence

> **Au-delà du programme** · La longueur d'onde se voit au lycée. En 3ème, on attend la vitesse de propagation, l'année-lumière et la notion de fréquence.

# Ce que la notion représente

## Une onde transporte de l'énergie, pas de matière

Quand le robot à ventouses de la cellule signale un carton par un **buzzer**, l'air vibre : une **onde sonore** se propage. L'air ne se déplace pas jusqu'à ton oreille : ce sont les molécules d'air qui oscillent sur place et transmettent la vibration de proche en proche. Une **onde** transporte de l'énergie **sans déplacer de matière**.

::: facile
Une **onde** transporte de l'énergie sans déplacer de matière.
Exemples : le son dans l'air, la houle à la surface de l'eau, la lumière.
:::

## Signal périodique : période, fréquence

Un signal qui se répète identique à lui-même est **périodique**. La **période** $T$ est la durée d'un motif (en secondes, s). La **fréquence** $f$ est le nombre de motifs par seconde :

$$f = \frac{1}{T}$$

Unité SI : le **hertz (Hz)**. $T = 0{,}02\,s$ donne $f = 50\,Hz$ : c'est la fréquence du courant alternatif du réseau (50 Hz en Europe).

![Un signal sinusoïdal : un motif dure T = 0,02 s, donc f = 1/T = 50 Hz](img/ondes-signal-periodique.svg)

## Longueur d'onde et vitesse de propagation

Sur une corde ou à la surface de l'eau, les « bosses » de l'onde sont séparées d'une distance appelée **longueur d'onde** $\lambda$ (en mètres). Si l'onde avance de $c$ mètres par seconde, chaque bosse met $T$ à arriver : on a $\lambda = c \times T$, donc :

$$c = \lambda \times f$$

## La lumière est une onde électromagnétique

La **lumière** se propage dans le vide à la vitesse constante :

$$c = 3{,}0 \times 10^8\,\text{m/s} = 300\,000\,\text{km/s}$$

Elle ne transporte que de l'énergie (pas de matière), et n'a pas besoin de milieu matériel : elle nous vient du Soleil à travers le vide. Le **spectre visible** va du violet ($\lambda \approx 400\,nm$) au rouge ($\lambda \approx 800\,nm$) ; au-delà, il y a l'ultraviolet et l'infrarouge (invisibles).

::: facile
La lumière va à c = 3,0 × 10⁸ m/s dans le vide.
La relation générale : c = λ × f.
Spectre visible : de 400 nm (violet) à 800 nm (rouge).
:::

```mermaid
flowchart TB
    S["Signal périodique<br/>période T, fréquence f = 1/T"] --> L["Longueur d'onde λ<br/>λ = c × T"]
    L --> R["c = λ × f<br/>(toutes les ondes)"]
    R --> LU["Lumière : c = 3,0 × 10⁸ m/s<br/>spectre 400–800 nm"]
    R --> SO["Son dans l'air : ≈ 340 m/s"]
```

> **À retenir** : toute onde périodique vérifie $c = \lambda f$ ; dans le vide, la lumière va à $c = 3{,}0\times 10^8\,m/s$.

# Les formules

## Fréquence, longueur d'onde, vitesse

$$f = \frac{1}{T} \qquad T = \frac{1}{f} \qquad c = \lambda \times f \qquad \lambda = \frac{c}{f}$$

**Ce que cela représente.**

- **Données.** Une onde sonore dans l'air : $c_{son} \approx 340\,m/s$, fréquence $f = 440\,Hz$ (la du diapason).
- **Méthode.** $\lambda = \dfrac{c}{f}$.
- **Résultat.**

  $$\lambda = \frac{340}{440} \approx 0{,}77\,m$$

- **Interprétation.** Les « bosses » de l'onde sonore sont espacées d'environ 77 cm : c'est la longueur d'onde du la 440.

| Symbole | Signification | Unité SI |
|---|---|---|
| $T$ | période | s |
| $f$ | fréquence | Hz = 1/s |
| $\lambda$ | longueur d'onde | m (souvent nm pour la lumière) |
| $c$ | vitesse de propagation (célérité) | m/s |

## Le regard du Système international

- Unités de base : **seconde (s)** et **mètre (m)** (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Le hertz est une unité dérivée : $1\,\text{Hz} = 1\,\text{s}^{-1}$.
- Pour la lumière, $\lambda$ est souvent en **nanomètres** : $1\,nm = 10^{-9}\,m$. Convertir avant : $\lambda = 600\,nm = 6{,}0\times 10^{-7}\,m$.

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $f = \dfrac{1}{T}$ | $s^{-1} = Hz$ ✓ |
| $c = \lambda \times f$ | $m \times s^{-1} = m/s$ ✓ |
| $\lambda = \dfrac{c}{f}$ | $\dfrac{m/s}{s^{-1}} = m$ ✓ |

**Exemple de conversion complète.** Lumière orange, $\lambda = 600\,nm = 6{,}0\times 10^{-7}\,m$ :

$$f = \frac{c}{\lambda} = \frac{3{,}0\times 10^8}{6{,}0\times 10^{-7}} = 5{,}0\times 10^{14}\,\text{Hz}$$

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Onde périodique<br/>T, f = 1/T, λ"] --> C["c = λ × f"]
    C --> L["Lumière : c = 3,0 × 10⁸ m/s"]
    C --> S["Son : ≈ 340 m/s dans l'air"]
    L --> T["Signaux et codage (techno ch. 7)<br/>Wi-Fi, objets connectés (ch. 8)"]
    S --> M["Mesures de distance<br/>(capteurs à ultrasons)"]
```

La relation $c = \lambda f$ relie trois grandeurs mesurables : c'est un outil universel. Les [signaux et codage](../technologie-3eme/07-signaux-codage-information.md) de la technologie utilisent les ondes (Wi-Fi à 2,4 GHz, infrarouge des télécommandes) pour transmettre de l'information.

# Exemple travaillé

**Combien de temps met la lumière du Soleil à nous parvenir ?** La distance Terre-Soleil est $d = 1{,}5\times 10^{11}\,m$. La lumière va à $c = 3{,}0\times 10^8\,m/s$.

**Étape 1, choisir la formule.** On connaît $d$ et $c$, on cherche $t$ : $c = \dfrac{d}{t}$, donc $t = \dfrac{d}{c}$.

**Étape 2, calculer.**

$$t = \frac{1{,}5\times 10^{11}}{3{,}0\times 10^8} = 0{,}5\times 10^3 = 500\,s$$

**Étape 3, convertir.** $500\,s = 8\,min\,20\,s$.

```python run
c = 3.0e8
d = 1.5e11
t = d / c
print(f"t = d/c = {d:.1e}/{c:.1e} = {t:.0f} s = {int(t//60)} min {int(t%60)} s")
```

![La droite d = c × t : à t = 500 s, d = 1,5 × 10¹¹ m (distance Terre-Soleil)](img/ondes-exemple-soleil.svg)

**Sur le graphe.** On lit $d = 1{,}5\times 10^{11}\,m$ pour $t = 500\,s$ ; la pente de la droite est $c = 3{,}0\times 10^8\,m/s$.

**Étape 4, interpréter.** On voit le Soleil avec 8 min 20 s de retard : si le Soleil « s'éteignait », on ne le saurait que 8 min 20 s plus tard.

# Pièges classiques

> **Piège 1** : confondre fréquence et période. $T = 0{,}02\,s$ et $f = 50\,Hz$ vont ensemble : $f = 1/T$. Dire « période 50 » ou « fréquence 0,02 » inverse tout **Détection :** la période est en secondes, la fréquence en hertz (par seconde).

> **Piège 2** : oublier de convertir les nm. Avec $\lambda = 600\,nm$ et $c = 3\times 10^8\,m/s$, écrire $f = \frac{3\times 10^8}{600}$ donne un nombre faux de 9 ordres de grandeur : convertir $\lambda = 6\times 10^{-7}\,m$ d'abord **Détection :** nm → m avant le calcul.

> **Piège 3** : croire que la lumière a besoin d'air. La lumière traverse le vide (Soleil → Terre) ; c'est le **son** qui a besoin d'un milieu matériel **Détection :** dans le vide, on voit mais on n'entend pas.

> **Piège 4** : confondre vitesse du son et de la lumière. L'éclair arrive avant le tonnerre : la lumière est environ un million de fois plus rapide que le son dans l'air **Détection :** compter les secondes entre éclair et tonnerre : 3 s ≈ 1 km.

> **Piège 5** : penser que « onde » = « danger ». Une onde transporte de l'énergie, mais l'énergie peut être faible (ondes radio) ou concentrée (ultraviolets) **Détection :** la fréquence dit la « couleur » de l'onde, donc son énergie par photon (approfondissement en terminale).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Fréquence et période (×1)

1. Un signal a une période $T = 0{,}5\,s$. Calculer sa fréquence.
2. Un signal a une fréquence $f = 100\,Hz$. Calculer sa période.

**Solution**

1. $f = \dfrac{1}{T} = \dfrac{1}{0{,}5} = 2\,Hz$.
2. $T = \dfrac{1}{f} = \dfrac{1}{100} = 0{,}01\,s = 10\,ms$.

::: demonstration

**Données.** $T$ en s ou $f$ en Hz.

**On cherche.** L'autre grandeur.

**Raisonnement.** Par définition, la fréquence est le nombre de périodes par seconde :

$$f = \frac{1}{T} \qquad T = \frac{1}{f}$$

**Conclusion.** $f$ et $T$ sont inverses l'une de l'autre ✓ ($s^{-1}$ et $s$).

:::

```python run
print("T = 0,5 s -> f =", 1/0.5, "Hz")
print("f = 100 Hz -> T =", 1/100, "s =", 1/100*1000, "ms")
```

## Exercice 2 — Longueur d'onde du la 440 (×2)

Le la du diapason a une fréquence $f = 440\,Hz$. Dans l'air, le son se propage à $c \approx 340\,m/s$. Calculer sa longueur d'onde.

**Solution.**

$$\lambda = \frac{c}{f} = \frac{340}{440} \approx 0{,}773\,m \approx 77\,cm$$

Vérification : $c = \lambda f = 0{,}773 \times 440 \approx 340\,m/s$ ✓.

::: demonstration

**Données.** $c$ en m/s, $f$ en Hz.

**On cherche.** $\lambda$.

**Raisonnement.** De $c = \lambda f$, on divise par $f \neq 0$ :

$$\lambda = \frac{c}{f}$$

**Conclusion.** $\lambda = \dfrac{c}{f}$, homogène : $\dfrac{m/s}{1/s} = m$ ✓.

:::

```python run
c, f = 340, 440
lam = c / f
print(f"λ = {c}/{f} = {lam:.3f} m = {lam*100:.0f} cm ; vérif c = λf = {lam*f:.1f} m/s")
```

![Une onde sinusoïdale de fréquence 440 Hz : les crêtes sont espacées de λ ≈ 0,77 m](img/ondes-ex2-la440.svg)

**Sur le graphe.** On mesure la distance entre deux crêtes : c'est $\lambda \approx 0{,}77\,m$, retrouvée par le calcul.

## Exercice 3 — Fréquence d'une lumière (×3)

Une lumière rouge a une longueur d'onde $\lambda = 700\,nm$ dans le vide. Calculer sa fréquence (rappel : $c = 3{,}0\times 10^8\,m/s$).

**Solution.** Convertir d'abord : $\lambda = 700\,nm = 7{,}0\times 10^{-7}\,m$.

$$f = \frac{c}{\lambda} = \frac{3{,}0\times 10^8}{7{,}0\times 10^{-7}} = \frac{3{,}0}{7{,}0}\times 10^{15} \approx 4{,}3\times 10^{14}\,\text{Hz}$$

::: demonstration

**Données.** $c$ en m/s, $\lambda$ en m (après conversion des nm).

**On cherche.** $f$.

**Raisonnement.** De $c = \lambda f$, on divise par $\lambda \neq 0$ :

$$f = \frac{c}{\lambda}$$

**Conclusion.** $f = \dfrac{c}{\lambda}$, homogène : $\dfrac{m/s}{m} = s^{-1} = Hz$ ✓.

:::

```python run
c = 3.0e8
lam_nm = 700
lam = lam_nm * 1e-9
f = c / lam
print(f"λ = {lam_nm} nm = {lam:.1e} m ; f = c/λ = {f:.2e} Hz = {f/1e14:.2f} × 10¹⁴ Hz")
```

## Exercice 4 — Distance d'un orage (×4, exercice pivot : mesure par capteur)

On voit l'éclair à $t = 0$ et on entend le tonnerre à $t = 6\,s$. Le son va à $340\,m/s$ et la lumière à $3{,}0\times 10^8\,m/s$. Estimer la distance de l'orage. (La cellule de palettisation utilise des capteurs à ultrasons qui mesurent des distances exactement sur ce principe : [chaîne d'information](../technologie-3eme/03-chaine-information.md).)

**Solution.** La lumière arrive quasiment instantanément ($t_{lum} = \frac{d}{3\times 10^8} \approx 0$). Le son met $t = 6\,s$ :

$$d = c_{son} \times t = 340 \times 6 = 2040\,m \approx 2\,km$$

Règle pratique : 3 s ≈ 1 km.

::: demonstration

**Données.** $c_{son}$, $t$ mesuré ; $c_{lum} \gg c_{son}$.

**On cherche.** $d$.

**Raisonnement.** $d = c_{lum}\,t_{lum} = c_{son}\,t_{son}$. Comme $c_{lum} \gg c_{son}$, on a $t_{lum} \ll t_{son}$ et $t \approx t_{son}$, donc :

$$d \approx c_{son} \times t$$

**Conclusion.** $d = c_{son}\,t$ (approximation excellente ici) ✓ (m = m/s × s).

:::

```python run
c_son, c_lum, t = 340, 3.0e8, 6
d_son = c_son * t
d_lum = c_lum * t
print(f"d (son) = {d_son} m ; d (lumière) = {d_lum:.3e} m -> écart négligeable")
print(f"distance estimée : {d_son/1000:.2f} km (règle : 3 s ≈ 1 km)")
```

![Un éclair à t = 0 (lumière, quasi instantanée) et le tonnerre à t = 6 s (son) : d = 340 × 6 = 2040 m](img/ondes-ex4-orage.svg)

**Sur le graphe.** La droite « son » (pente 340 m/s) atteint 2040 m à t = 6 s ; la droite « lumière » est verticale (pente énorme) : l'écart temporel vient de la lenteur du son.

## Exercice 5 — c = λ·f en lettres, spectre visible (×5, synthèse)

1. Démontrer, à partir de $\lambda = c\,T$ et $f = 1/T$, que $c = \lambda f$.
2. Le spectre visible va de $\lambda_{violet} = 400\,nm$ à $\lambda_{rouge} = 800\,nm$. Calculer les fréquences correspondantes (valeurs approchées, en Hz).
3. Une onde radio Wi-Fi de la cellule a $f = 2{,}4\,GHz = 2{,}4\times 10^9\,Hz$. Calculer sa longueur d'onde.

**Solution.**

1. $\lambda = c\,T = c \times \dfrac{1}{f}$, donc $c = \lambda f$.
2. $f_{violet} = \dfrac{3{,}0\times 10^8}{4{,}0\times 10^{-7}} = 7{,}5\times 10^{14}\,Hz$ ; $f_{rouge} = \dfrac{3{,}0\times 10^8}{8{,}0\times 10^{-7}} = 3{,}75\times 10^{14}\,Hz \approx 3{,}8\times 10^{14}\,Hz$. Le rouge a la plus petite fréquence du visible.
3. $\lambda = \dfrac{c}{f} = \dfrac{3{,}0\times 10^8}{2{,}4\times 10^9} = 0{,}125\,m = 12{,}5\,cm$.

::: demonstration

**Théorème.** Pour toute onde périodique de célérité $c$, période $T$, fréquence $f$ et longueur d'onde $\lambda$ :

$$c = \lambda \times f$$

**Démonstration.** La longueur d'onde est la distance parcourue pendant une période : $\lambda = c \times T$. Or $T = \dfrac{1}{f}$, donc :

$$\lambda = c \times \frac{1}{f} \Rightarrow c = \lambda \times f$$

**Interprétation** : à célérité fixée, $\lambda$ et $f$ varient en sens inverse — les grandes longueurs d'onde (radio) ont de petites fréquences. **Analyse d'unités** : $m \times s^{-1} = m/s$ ✓.

:::

```python run
c = 3.0e8
for lam_nm, nom in [(400, "violet"), (800, "rouge")]:
    f = c / (lam_nm * 1e-9)
    print(f"{nom} {lam_nm} nm : f = {f:.2e} Hz")
lam_wifi = c / 2.4e9
print(f"Wi-Fi 2,4 GHz : λ = {lam_wifi} m = {lam_wifi*100:.1f} cm")
```

# Ce qu'il faut retenir

- Une **onde** transporte de l'énergie sans déplacer de matière (son, houle, lumière).
- Signal périodique : **période** $T$ (s), **fréquence** :
  - $\boldsymbol{f = \dfrac{1}{T}}$ (Hz)
- **Longueur d'onde** $\lambda$ (m) et célérité $c$ :
  - $\boldsymbol{c = \lambda \times f}$, $\boldsymbol{\lambda = \dfrac{c}{f}}$
- Lumière dans le vide : $\boldsymbol{c = 3{,}0 \times 10^8\,m/s}$ ; spectre visible 400 nm (violet) – 800 nm (rouge).
- Son dans l'air : ≈ 340 m/s. $1\,nm = 10^{-9}\,m$ : convertir avant.
- Image mentale : des vagues qui avancent, espacées de λ, à la vitesse c.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Fréquence depuis la période | $f = \frac{1}{T}$ | Exercice 1 |
| Longueur d'onde d'un son | $\lambda = \frac{c_{son}}{f}$ | Exercice 2 |
| Fréquence d'une lumière | $f = \frac{c}{\lambda}$ (λ en m !) | Exercice 3 |
| Distance d'un orage | $d = 340 \times t$ (3 s ≈ 1 km) | Exercice 4 |
| Longueur d'onde radio | $\lambda = \frac{c}{f}$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — ondes, fréquence, longueur d'onde, 3e](https://www.youtube.com/results?search_query=onde+fr%C3%A9quence+longueur+d%27onde+3%C3%A8me+cours)
- [YouTube — vitesse de la lumière, spectre visible](https://www.youtube.com/results?search_query=vitesse+lumi%C3%A8re+spectre+visible+3%C3%A8me)
- [Signaux et codage de l'information (technologie 3e, ch. 7)](../technologie-3eme/07-signaux-codage-information.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
