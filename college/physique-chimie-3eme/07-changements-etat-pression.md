---
id: Timmy-PHY-3EM-ETA-007
titre: Changements d'état, température et pression
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, changements d'état, température, pression, p = F/S, pascal, bar, modèle particulaire]
ordre: 7
resume: La matière existe sous trois états (solide, liquide, gaz) ; les changements d'état (fusion, vaporisation…) se font à température constante pour un corps pur (eau : 0 °C, 100 °C à 1 bar). La pression p = F/S se mesure en pascals (1 Pa = 1 N/m²) ; le compresseur de la cellule fournit de l'air à 6 bar. La température se mesure en °C (usuel) ou en kelvin (K, SI).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matière et masse volumique](01-constitution-matiere-masse-volumique.md) · **Sert à** : [mélanges et solutions](08-melanges-solutions-concentration.md), [transformations chimiques](09-transformations-chimiques-bilan.md) → pression et température (2de) · [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md) (air comprimé à 6 bar)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et transformations de la matière : états de la matière, changements d'état, température, pression, modèle particulaire

# Ce que la notion représente

## Trois états, et des passages entre eux

L'eau existe à l'état **solide** (glace), **liquide** ou **gaz** (vapeur). Les **changements d'état** : fusion (solide → liquide), vaporisation (liquide → gaz), condensation (gaz → liquide), solidification (liquide → solide). Pour un corps pur comme l'eau, ils se produisent à **température constante** : fusion à 0 °C, ébullition à 100 °C (à la pression atmosphérique, 1 bar ≈ 1013 hPa).

::: facile
Trois états : **solide**, **liquide**, **gaz**.
Fusion à 0 °C et ébullition à 100 °C pour l'eau (à 1 bar).
Un changement d'état se fait à température constante (corps pur).
:::

![1. Les trois états de l'eau et les changements d'état : glace → eau liquide → vapeur. 2. Le palier de fusion à 0 °C et le palier d'ébullition à 100 °C sur un graphique température en fonction du temps](img/etats-changements.svg)

## Le modèle particulaire

La matière est faite de particules (atomes, molécules) en **agitation permanente**. Dans un solide, elles sont serrées et vibrent sur place ; dans un liquide, elles glissent les unes sur les autres ; dans un gaz, elles sont très espacées et vont dans tous les sens. Chauffer augmente l'agitation.

## La température

La **température** mesure l'agitation des particules. Unité usuelle : le **degré Celsius (°C)**. Unité SI : le **kelvin (K)** :

$$T(K) = \theta(\degree C) + 273{,}15$$

(0 °C = 273,15 K ; on écrit souvent 273 K en simplifié). La température ne se mesure pas « en degrés » au sens du SI : le kelvin est une unité de base.

## La pression : une force répartie sur une surface

Un gaz exerce sur les parois de son récipient une **pression** $p$ : une force $F$ répartie sur une surface $S$ :

$$p = \frac{F}{S}$$

Unité SI : le **pascal (Pa)**, avec $1\,\text{Pa} = 1\,\text{N/m}^2$. Usuelles : le **bar** ($1\,bar = 10^5\,Pa$) et l'hectopascal ($1\,hPa = 100\,Pa$, météo). La pression atmosphérique normale vaut environ $1\,bar = 1013\,hPa$. Le compresseur de la cellule de palettisation fournit de l'air comprimé à **6 bar**.

**Ce que cela représente.** La ventouse du robot tient le carton grâce à la **différence de pression** : l'air extérieur (1 bar) pousse plus fort que l'air raréfié sous la ventouse.

::: facile
**Pression** : p = F / S. Unité : le pascal (Pa) = N/m².
1 bar = 10⁵ Pa. Air comprimé de la cellule : 6 bar.
Température : en °C ou en kelvins (T(K) = θ(°C) + 273,15).
:::

```mermaid
flowchart TB
    P["Particules en agitation<br/>(modèle particulaire)"] --> E["Trois états :<br/>solide, liquide, gaz"]
    E --> C["Changements d'état<br/>à température constante"]
    F["Force F sur une surface S"] --> PR["Pression<br/>p = F / S (Pa)"]
    C --> T["Température θ (°C)<br/>T (K) = θ + 273,15"]
```

> **À retenir** : $p = F/S$ en pascals (1 bar = 10⁵ Pa) ; l'eau fond à 0 °C et bout à 100 °C à 1 bar ; le kelvin est l'unité SI de température.

# Les formules

## Pression et température

$$p = \frac{F}{S} \qquad F = p \times S \qquad S = \frac{F}{p}$$

$$T(K) = \theta(\degree C) + 273{,}15$$

**Ce que cela représente.**

- **Données.** La ventouse du robot de la cellule a une surface $S = 20\,cm^2 = 2\times 10^{-3}\,m^2$. La différence de pression avec l'extérieur est $\Delta p = 0{,}6\,bar = 6\times 10^4\,Pa$ (air à 0,4 bar sous la ventouse, extérieur à 1 bar).
- **Méthode.** On convertit la surface en m² **avant** le calcul, puis $F = \Delta p \times S$.
- **Résultat.**

  $$F = 6\times 10^4 \times 2\times 10^{-3} = 120\,N$$

- **Interprétation.** La ventouse exerce 120 N sur le carton : assez pour soulever le carton de 12 kg (poids ≈ 118 N, [chapitre 3](03-forces-poids-equilibre.md)) — c'est juste, d'où l'intérêt d'une ventouse un peu plus grande en pratique.

| Symbole | Signification | Unité SI | Usuel |
|---|---|---|---|
| $p$ | pression | Pa | bar, hPa |
| $F$ | force pressante | N | — |
| $S$ | surface | m² | cm² |
| $\theta$ | température | — | °C |
| $T$ | température absolue | K | — |

## Le regard du Système international

- Unités de base : **kelvin (K)** pour la température, **mètre (m)**, **seconde (s)**, **kilogramme (kg)** (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Unité dérivée : $1\,\text{Pa} = 1\,\text{N/m}^2 = 1\,\text{kg·m}^{-1}\text{·s}^{-2}$.
- Conversions avant le calcul : $1\,bar = 10^5\,Pa$ ; $1\,cm^2 = 10^{-4}\,m^2$ ; $20\,cm^2 = 2\times 10^{-3}\,m^2$ ; $0\,\degree C = 273{,}15\,K$ ; $100\,\degree C = 373{,}15\,K$.

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $p = \dfrac{F}{S}$ | $N / m^2 = Pa$ ✓ |
| $F = p \times S$ | $Pa \times m^2 = N$ ✓ |
| $T = \theta + 273{,}15$ | K = °C + constante (les échelles ont le même pas : 1 °C = 1 K en différence) ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Modèle particulaire<br/>(ch. 1)"] --> E["États et changements<br/>d'état (0 °C, 100 °C)"]
    F["Forces (ch. 3)"] --> P["Pression p = F/S"]
    P --> V["Ventouse du robot,<br/>air comprimé 6 bar (techno ch. 2)"]
    E --> R["Réactions chimiques<br/>(ch. 9) : la température agit"]
```

La pression $p = F/S$ relie les forces du [chapitre 3](03-forces-poids-equilibre.md) aux surfaces ; c'est le principe de la ventouse et du vérin pneumatique de la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md). Les changements d'état expliquent la vapeur d'eau dans l'air comprimé (sécheur d'air).

# Exemple travaillé

**Quelle force exerce l'air comprimé sur le piston d'un vérin ?** Le vérin de la cellule a un piston de diamètre $d = 40\,mm$, soit une surface $S = \pi r^2$ avec $r = 20\,mm = 0{,}02\,m$. L'air comprimé est à $p = 6\,bar = 6\times 10^5\,Pa$.

**Étape 1, calculer la surface.**

$$S = \pi \times r^2 = \pi \times (0{,}02)^2 = \pi \times 4\times 10^{-4} \approx 1{,}26\times 10^{-3}\,m^2$$

**Étape 2, calculer la force.**

$$F = p \times S = 6\times 10^5 \times 1{,}26\times 10^{-3} \approx 754\,N$$

**Étape 3, vérifier.** En unités usuelles : $F \approx 754\,N$, soit un poids d'environ $754/9{,}8 \approx 77\,kg$ : un vérin de 40 mm à 6 bar soulève environ 77 kg — cohérent avec les abaques des fabricants.

```python run
import math
p = 6e5
r = 0.02
S = math.pi * r**2
F = p * S
print(f"S = π r² = {S:.4e} m² ; F = p S = {F:.0f} N (≈ {F/9.8:.0f} kg)")
```

![Le vérin : piston de diamètre 40 mm (S ≈ 12,6 cm²) sous 6 bar → F ≈ 754 N](img/etats-exemple-verin.svg)

**Sur le graphe.** La surface du piston est coloriée ; la flèche résultante représente les 754 N exercés par l'air comprimé.

**Étape 4, interpréter.** C'est cette force qui pousse le carton sur le convoyeur de la cellule de palettisation.

# Pièges classiques

> **Piège 1** : calculer p = F/S avec des cm². $S = 20\,cm^2$, $F = 120\,N$ : $p = 120/20 = 6$ « Pa » est faux de 4 ordres de grandeur ; il faut $S = 2\times 10^{-3}\,m^2$, donc $p = 6\times 10^4\,Pa$ **Détection :** convertir la surface en m² avant.

> **Piège 2** : confondre bar et Pa. $1\,bar = 10^5\,Pa$, pas 1 Pa ni 100 Pa **Détection :** retenir « 1 bar ≈ la pression atmosphérique ≈ 10⁵ Pa ».

> **Piège 3** : croire que l'ébullition est toujours à 100 °C. À 1 bar oui ; en altitude (pression plus faible), l'eau bout plus tôt (vers 90 °C à 3000 m) ; dans une cocotte-minute (2 bar), vers 120 °C **Détection :** la température de changement d'état dépend de la pression.

> **Piège 4** : confondre °C et K. 0 °C = 273,15 K, mais une différence de 10 °C = 10 K. On ne convertit que les températures absolues : $T(K) = \theta + 273{,}15$ ; on ne convertit jamais une différence en ajoutant 273 **Détection :** « 25 °C » en kelvin vaut 298 K, pas 25 K.

> **Piège 5** : penser que la pression se « perd ». Dans un circuit pneumatique, la pression baisse à cause des pertes de charge (frottements dans les tuyaux), pas par magie **Détection :** un compresseur maintient 6 bar en amont, les vérins reçoivent un peu moins.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Conversions de pression et de température (×1)

1. Convertir $2\,bar$ en Pa. 2. Convertir $1013\,hPa$ en bar. 3. Convertir $25\,\degree C$ en K. 4. Convertir $373\,K$ en °C.

**Solution**

1. $2\,bar = 2\times 10^5\,Pa = 200\,000\,Pa$.
2. $1013\,hPa = 1013 \times 100\,Pa = 101\,300\,Pa = 1{,}013\,bar$.
3. $T = 25 + 273{,}15 = 298{,}15\,K \approx 298\,K$.
4. $\theta = 373 - 273{,}15 = 99{,}85\,\degree C \approx 100\,\degree C$ (l'ébullition de l'eau à 1 bar ✓).

::: demonstration

**Données.** $1\,bar = 10^5\,Pa$, $1\,hPa = 10^2\,Pa$, $T(K) = \theta(\degree C) + 273{,}15$.

**On cherche.** Les conversions.

**Raisonnement.** Par définition des préfixes et de l'échelle absolue :

$$1\,bar = 10^5\,Pa \qquad T = \theta + 273{,}15$$

**Conclusion.** Conversions directes ; l'échelle Celsius et l'échelle kelvin ont le même pas (1 °C = 1 K en différence), seul le zéro change ✓.

:::

```python run
print("2 bar =", 2e5, "Pa")
print("1013 hPa =", 1013*100/1e5, "bar")
print("25 °C =", 25 + 273.15, "K")
print("373 K =", 373 - 273.15, "°C")
```

## Exercice 2 — Pression d'un pneu (×2)

Un pneu de chariot est gonflé à $p = 2{,}5\,bar$ (pression relative, au-dessus de l'atmosphérique). La surface de contact au sol est $S = 50\,cm^2$ par pneu, 4 pneus. Quelle force totale le sol exerce-t-il sur le chariot chargé ?

**Solution.** Convertir : $p = 2{,}5\times 10^5\,Pa$ (relative) et $S_{tot} = 4 \times 50\,cm^2 = 200\,cm^2 = 2\times 10^{-2}\,m^2$.

$$F = p \times S_{tot} = 2{,}5\times 10^5 \times 2\times 10^{-2} = 5000\,N$$

Le poids du chariot chargé vaut donc environ 5000 N, soit une masse d'environ $\frac{5000}{9{,}8} \approx 510\,kg$.

::: demonstration

**Données.** $p$ en Pa, $S$ en m².

**On cherche.** $F$.

**Raisonnement.** De $p = \dfrac{F}{S}$, on multiplie par $S$ :

$$F = p \times S$$

**Conclusion.** $F = p\,S$, homogène : $Pa \times m^2 = N$ ✓.

:::

```python run
p, S = 2.5e5, 4 * 50e-4
F = p * S
print(f"F = {p} × {S} = {F:.0f} N ; masse ≈ {F/9.8:.0f} kg")
```

## Exercice 3 — Force sur une ventouse (×3)

Une ventouse de surface $S = 10\,cm^2$ est collée sur une vitre ; l'air extérieur pousse à $p_{atm} = 1\,bar = 10^5\,Pa$ et l'air intérieur est pompé à $p_{int} = 0{,}2\,bar$. Calculer la force qui maintient la ventouse.

**Solution.** $S = 10\,cm^2 = 10^{-3}\,m^2$. La différence de pression : $\Delta p = 10^5 - 2\times 10^4 = 8\times 10^4\,Pa$.

$$F = \Delta p \times S = 8\times 10^4 \times 10^{-3} = 80\,N$$

::: demonstration

**Données.** $p_{ext}$, $p_{int}$, $S$.

**On cherche.** La force résultante $F$.

**Raisonnement.** Chaque côté exerce $F = p\,S$ ; la résultante vaut $(
 p_{ext} - p_{int})\,S$ :

$$F = (p_{ext} - p_{int}) \times S = \Delta p \times S$$

**Conclusion.** C'est la **différence** de pression qui compte ✓.

:::

```python run
S = 10e-4
dp = 1e5 - 0.2e5
F = dp * S
print(f"Δp = {dp:.0e} Pa ; F = Δp × S = {F:.0f} N")
```

![Deux flèches de part et d'autre de la ventouse : 100 000 Pa à l'extérieur, 20 000 Pa à l'intérieur ; résultante 80 N vers l'intérieur](img/etats-ex3-ventouse.svg)

**Sur le graphe.** La flèche extérieure est plus longue : la résultante pousse la ventouse contre la vitre.

## Exercice 4 — Vérin de la cellule de palettisation (×4, exercice pivot : chaîne d'énergie)

Un vérin de la cellule ([chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)) a un piston de diamètre $d = 50\,mm$ et reçoit de l'air à $p = 6\,bar$. La tige a un diamètre de $10\,mm$.

1. Calculer la surface du piston $S$ (en m²).
2. Calculer la force $F$ exercée par l'air comprimé.
3. Cette force suffit-elle pour déplacer une caisse de 40 kg sur le convoyeur (on suppose un frottement nul pour le calcul) ?

**Solution.**

1. $r = 25\,mm = 0{,}025\,m$ ; $S = \pi r^2 = \pi \times 6{,}25\times 10^{-4} \approx 1{,}96\times 10^{-3}\,m^2$.
2. $F = p \times S = 6\times 10^5 \times 1{,}96\times 10^{-3} \approx 1178\,N$.
3. Le poids de la caisse : $P = 40 \times 9{,}8 = 392\,N$. Comme $1178 > 392$, **oui**, le vérin peut déplacer la caisse (même en tenant compte d'un frottement raisonnable).

::: demonstration

**Données.** $p$, $r$ du piston.

**On cherche.** $F$.

**Raisonnement.** $S = \pi r^2$ puis $F = p\,S$ :

$$F = p \times \pi r^2$$

**Conclusion.** $F = p\,\pi r^2$ ; comparaison avec le poids $P = m\,g$ du chapitre 3 ✓.

:::

```python run
import math
p, d = 6e5, 0.050
r = d / 2
S = math.pi * r**2
F = p * S
P = 40 * 9.8
print(f"S = {S:.4e} m² ; F = {F:.0f} N ; poids caisse = {P} N ; F > P : {F > P}")
```

![Le vérin de 50 mm sous 6 bar : S ≈ 19,6 cm², F ≈ 1178 N, capable de déplacer une caisse de 40 kg (392 N)](img/etats-ex4-verin.svg)

**Sur le graphe.** La flèche de 1178 N dépasse largement la flèche de poids de 392 N.

## Exercice 5 — Pression en lettres, loi des gaz simplifiée (×5, synthèse)

Un gaz est enfermé dans un cylindre par un piston de surface $S$ qui peut coulisser. La pression du gaz est $p$, sa force sur le piston $F$.

1. Exprimer $p$ en fonction de $F$ et $S$, puis $F$ en fonction de $p$ et $S$.
2. Le piston est poussé par une masse $m = 20\,kg$ posée dessus (son poids). La surface vaut $S = 4\,cm^2$. Calculer la pression du gaz à l'équilibre (on néglige la pression atmosphérique). ($g = 9{,}8\,N/kg$.)
3. Généralisation : si on double la masse, que devient la pression ? Justifier en lettres.

**Solution.**

1. $p = \dfrac{F}{S}$ et $F = p \times S$.
2. $F = m\,g = 20 \times 9{,}8 = 196\,N$ ; $S = 4\,cm^2 = 4\times 10^{-4}\,m^2$.

   $$p = \frac{196}{4\times 10^{-4}} = 4{,}9\times 10^5\,Pa = 4{,}9\,bar$$

3. Si $m' = 2m$, alors $F' = 2F$ et $p' = \dfrac{2F}{S} = 2p$ : la pression **double** (proportionnalité, fil 1).

::: demonstration

**Théorème.** À l'équilibre, la pression d'un gaz sous un piston de surface $S$ portant une masse $m$ vaut :

$$p = \frac{m\,g}{S}$$

**Démonstration.** Le piston est en équilibre : la force du gaz $F = p\,S$ compense le poids $P = m\,g$, donc $p\,S = m\,g$, d'où :

$$p = \frac{m\,g}{S}$$

Si la masse double, $p$ double : $p$ est proportionnelle à $m$ à $S$ fixée. **Analyse d'unités** : $\dfrac{kg \times N/kg}{m^2} = \dfrac{N}{m^2} = Pa$ ✓.

:::

```python run
g, m, S = 9.8, 20, 4e-4
p = m * g / S
print(f"p = {m}×{g}/{S} = {p:.3e} Pa = {p/1e5} bar ; si m double : {2*p/1e5} bar")
```

# Ce qu'il faut retenir

- Trois états (solide, liquide, gaz) ; changements d'état à température constante pour un corps pur : eau, fusion 0 °C, ébullition 100 °C à 1 bar.
- **Pression** :
  - $\boldsymbol{p = \dfrac{F}{S}}$ (Pa = N/m²), $\boldsymbol{F = p \times S}$
- $1\,bar = 10^5\,Pa$ ; pression atmosphérique ≈ 1 bar = 1013 hPa ; cellule : 6 bar.
- Température : °C usuel, **K** dans le SI : $\boldsymbol{T(K) = \theta(\degree C) + 273{,}15}$.
- Convertir cm² → m² et bar → Pa **avant** le calcul.
- Image mentale : le gaz pousse sur toute la paroi, comme un poids réparti.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une pression | $p = \frac{F}{S}$ (S en m² !) | Les formules |
| Trouver la force pressante | $F = p \times S$ | Exemple travaillé |
| Convertir bar → Pa | × 10⁵ | Exercice 1 |
| Convertir °C → K | + 273,15 | Exercice 1 |
| Force d'un vérin pneumatique | $F = p \times \pi r^2$ | Exercice 4 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — états de la matière, changements d'état, 3e](https://www.youtube.com/results?search_query=%C3%A9tats+mati%C3%A8re+changements+%C3%A9tat+3%C3%A8me+cours)
- [YouTube — pression p = F/S, pascal, bar, 3e](https://www.youtube.com/results?search_query=pression+p%3DF%2FS+pascal+bar+3%C3%A8me+cours)
- [Chaîne d'énergie et air comprimé (technologie 3e, ch. 2)](../technologie-3eme/02-chaine-energie.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
