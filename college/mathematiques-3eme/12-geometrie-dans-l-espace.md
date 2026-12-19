---
id: Timmy-MAT-3EM-GESP-001
titre: Géométrie dans l'espace : solides usuels, volumes et sections
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, géométrie dans l'espace, volume, cylindre, cône, pyramide, boule, section plane, litres]
ordre: 12
resume: L'espace a trois dimensions : les solides usuels (pavé, cylindre, pyramide, cône, boule) ont un volume en m³. Couper un solide par un plan parallèle à sa base donne une réduction de Thalès : aires en k², volumes en k³. À l'atelier : réservoirs en cylindres, cônes de copeaux, trémies en pyramides.
---

> **Fil rouge 3 (géométrie & formes)** · **Vient de** : [Thalès](10-theoreme-de-thales.md) (ch. 10, agrandissements k²/k³) et [cosinus](11-trigonometrie-cosinus.md) (ch. 11, triangle rectangle) · **Sert à** : [rotation](13-transformations-rotation.md) (ch. 13) → 2de : géométrie dans l'espace (vecteurs, droites et plans)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · volumes et aires de solides usuels (pavé, cylindre, pyramide, cône, boule) ; sections planes de solides usuels

# Ce que la notion représente

## Trois dimensions, un volume

Une feuille de tôle a une **aire** (en m²) ; une pièce pleine a un **volume** (en m³) : c'est l'espace qu'elle occupe. Le volume se mesure en « pavés unités » : un pavé de 1 m × 1 m × 1 m fait 1 m³. C'est l'unité du SI pour les volumes (avec le litre : 1 L = 1 dm³ = 10⁻³ m³).

Les solides usuels de l'atelier et du laboratoire :

![Solides usuels et volumes : pavé V = L×l×h ; cylindre V = π r² h ; pyramide V = B h/3 ; cône V = π r² h/3 ; boule V = 4/3 π r³ et sphère S = 4 π r²](img/espace-solides.svg)

::: facile
Un volume se mesure en m³ (ou en L : 1 L = 1 dm³).
Pavé : V = L × l × h. Cylindre : V = π r² h.
Pyramide et cône : V = (aire de la base) × h / 3.
Boule : V = 4/3 π r³ ; sphère (surface) : S = 4 π r².
:::

## Le cylindre et le cône : le tiers

Un **cylindre** a deux bases qui sont des disques de rayon $r$, et une hauteur $h$ : $V = \pi r^2 h$. Un **cône** a la même base et la même hauteur, mais il « rétrécit » vers son sommet : son volume vaut **le tiers** du cylindre : $V = \pi r^2 h / 3$. Même règle pour la pyramide : $V = B h / 3$ où $B$ est l'aire de la base. C'est le même « /3 » que dans l'aire d'un triangle (base × hauteur / 2) : on passe d'une surface à un volume, le facteur 1/3 remplace le 1/2.

![Réservoir cylindrique : r = 0,4 m, h = 1,2 m ; V = π × 0,4² × 1,2 = 0,192 π ≈ 0,603 m³ = 603 L](img/espace-cylindre.svg)

::: facile
Cylindre : V = π r² h. Cône : V = π r² h / 3.
Le cône vaut le tiers du cylindre de même base et hauteur.
Pyramide : V = B h / 3.
:::

## La boule et la sphère

La **boule** est le solide plein limité par une **sphère** (la surface). Rayon $r$ : volume $V = \frac{4}{3}\pi r^3$, aire de la sphère $S = 4\pi r^2$. La sphère est la surface, la boule est le plein.

![Boule de rayon 0,5 m : S = 4 π r² = π ≈ 3,14 m² ; V = 4/3 π r³ ≈ 0,524 m³ = 524 L](img/espace-boule.svg)

::: facile
Boule de rayon r : V = 4/3 π r³.
Sphère (surface seule) : S = 4 π r².
La sphère est la coque ; la boule est le plein.
:::

## Section par un plan parallèle à la base

Couper une pyramide ou un cône par un plan **parallèle à la base** donne une section semblable à la base : c'est une **réduction** de coefficient $k$ (chapitre 10). Si le plan est à la distance $h'$ du sommet sur une hauteur totale $h$, alors $k = h'/h$ : les longueurs de la section sont ×$k$, son aire ×$k^2$, et le volume du petit solide coupé ×$k^3$.

![Cône de fraisage R = 30 mm, H = 80 mm, coupé à h = 20 mm du sommet : r = 7,5 mm car r/R = h/H = 0,25 (Thalès)](img/espace-cone.svg)

::: facile
Section // base : réduction de coefficient k = h'/h.
Aire de la section × k² ; volume du petit solide × k³.
Le cône tronqué = grand cône − petit cône.
:::

# Les formules

| Solide | Volume | Surface (si utile) | Patron / repérage |
|---|---|---|---|
| Pavé droit (L, l, h) | $V = L\times l\times h$ | aire totale $S = 2(Ll + Lh + lh)$ | 12 arêtes, 6 faces |
| Cylindre (rayon $r$, hauteur $h$) | $V = \pi r^2 h$ | aire latérale $S_{lat} = 2\pi r h$ | 2 bases = disques |
| Pyramide (base d'aire $B$, hauteur $h$) | $V = \frac{B\times h}{3}$ | — | sommet au-dessus du centre |
| Cône (rayon $r$, hauteur $h$) | $V = \frac{\pi r^2 h}{3}$ | aire latérale $S_{lat} = \pi r g$ avec $g = \sqrt{r^2+h^2}$ | génératrice $g$ |
| Boule (rayon $r$) | $V = \frac{4}{3}\pi r^3$ | sphère $S = 4\pi r^2$ | centre = centre de la sphère |
| Section // base (coefficient $k$) | $V_{petit} = k^3 V_{grand}$ | aire de section $S_{section} = k^2 S_{base}$ | $k = h'/h$ (ch. 10) |

Conversions usuelles : $1\ \text{m}^3 = 1000\ \text{L}$ ; $1\ \text{L} = 1\ \text{dm}^3 = 1000\ \text{cm}^3 = 1000\ \text{mL}$ ; $1\ \text{cm}^3 = 1\ \text{mL}$ — mêmes conversions avant le calcul que kWh ↔ MJ : [énergie, conversions et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md).

## Le regard du Système international

Le **mètre cube** (symbole m³) est l'unité SI de volume (BIPM, [SI](https://www.bipm.fr/fr/publications/si-brochure/)). Le **litre** (L) n'est pas une unité SI mais est accepté avec le SI : par définition $1\ \text{L} = 1\ \text{dm}^3 = 10^{-3}\ \text{m}^3$ (comité international des poids et mesures). Conséquence pratique : un réservoir de 603 L contient 0,603 m³ d'huile de coupe.

| Grandeur | Unité SI | Symbole | Équivalences atelier |
|---|---|---|---|
| Volume | mètre cube | m³ | 1 m³ = 1000 L = 10⁶ cm³ |
| Capacité | litre (accepté) | L | 1 L = 1 dm³ = 1000 cm³ = 1000 mL |
| Aire (sphère, base) | mètre carré | m² | 1 m² = 10⁴ cm² |
| Longueur (rayon, hauteur) | mètre | m | 1 m = 100 cm = 1000 mm |

::: facile
Volume en m³. Capacité en L : 1 L = 1 dm³ = 10⁻³ m³.
Cône = cylindre / 3. Boule : V = 4/3 π r³, S = 4 π r².
Section // base : × k² en aire, × k³ en volume.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
  A["3e ch.10<br/>Thalès : k, k², k³"] --> B["3e ch.12<br/>Espace : sections // base, volumes"]
  C["3e ch.11<br/>cosinus : triangle rectangle"] --> B
  B --> D["3e ch.13<br/>Rotation"]
  B --> E["2de : géométrie dans l'espace"]
```

Le chapitre 10 donnait les rapports $k$, $k^2$, $k^3$ pour les agrandissements dans le plan ; ici on les applique en **volume** pour les sections d'un solide. Le cosinus (ch. 11) sert à calculer la génératrice $g = \sqrt{r^2+h^2}$ d'un cône (Pythagore dans le triangle rectangle axial).

# Exemple travaillé

**Énoncé (atelier GMP).** Le réservoir d'huile de coupe d'une fraiseuse CNC est un cylindre de rayon $r = 0,4\ \text{m}$ et de hauteur $h = 1,2\ \text{m}$. Quel volume d'huile contient-il, en m³ puis en litres ? (passer du volume à la masse avec la masse volumique : [matériaux et essais](../technologie-3eme/05-materiaux-essais.md))

**Étape 1 — identifier le solide.** Deux bases circulaires identiques, un axe vertical : c'est un cylindre droit.

**Étape 2 — écrire la formule.** $V = \pi r^2 h$.

**Étape 3 — convertir et calculer.** $r = 0,4$ m et $h = 1,2$ m sont déjà en mètres (SI) : $V = \pi \times 0,4^2 \times 1,2 = \pi \times 0,16 \times 1,2 = 0,192\pi\ \text{m}^3$.

**Étape 4 — valeur approchée.** $V \approx 0,192 \times 3,141593 = 0,603186\ \text{m}^3$, soit environ $0,603\ \text{m}^3$.

**Étape 5 — convertir en litres.** $1\ \text{m}^3 = 1000\ \text{L}$, donc $V \approx 603,186\ \text{L} \approx 603\ \text{L}$.

```python run
# Deux chemins indépendants : m³ direct, puis dm³ (1 L = 1 dm³)
import math
r, h = 0.4, 1.2                      # en m (SI)
V_m3 = math.pi * r**2 * h            # chemin 1 : formule SI
print(f"V = {V_m3:.6f} m³")
V_dm3 = V_m3 * 1000                  # 1 m³ = 1000 dm³
print(f"V = {V_dm3:.3f} dm³ = {V_dm3:.3f} L")   # chemin 2 : 1 dm³ = 1 L
# contre-vérification : r et h en dm dès le départ
r_dm, h_dm = 4.0, 12.0
V_L = math.pi * r_dm**2 * h_dm
print(f"contre-vérif en dm : V = {V_L:.3f} L")
```

![Réservoir cylindrique r = 0,4 m, h = 1,2 m : V = 0,192 π ≈ 0,603 m³ ≈ 603 L](img/espace-cylindre.svg)

**Sur le graphe.** Le volume croît comme le carré du rayon : doubler le rayon quadruple le volume (chapitre 10, rapport $k^2$ appliqué à l'aire de la base).

# Pièges classiques

> **Piège 1 — confondre sphère et boule.** La sphère est la surface ($S = 4\pi r^2$, en m²) ; la boule est le solide plein ($V = \frac{4}{3}\pi r^3$, en m³). « La boule de pétanque » = le plein ; « sa surface » = la sphère **Détection :** surface = sphère (m²), volume = boule (m³) ; regarder l'unité demandée.

> **Piège 2 — oublier le tiers pour le cône.** Le cône de même base et même hauteur que le cylindre vaut **un tiers** de son volume, pas la moitié. $V_{cône} = \frac{\pi r^2 h}{3}$ **Détection :** cône de même base et même hauteur = cylindre ÷ 3.

> **Piège 3 — mélanger les unités.** Si $r$ est en cm et $h$ en m, convertir d'abord (tout en cm ou tout en m). Un volume en cm × m n'a pas de sens : $V = \pi \times 40^2 \times 1,2$ avec des unités mélangées est faux ; $r = 0,40$ m d'abord **Détection :** on convertit d'abord, tout dans la même unité ; un volume cm × m n'a pas de sens.

> **Piège 4 — confondre m³ et L.** $1\ \text{m}^3 = 1000\ \text{L}$, et $1\ \text{L} = 1\ \text{dm}^3 = 1000\ \text{cm}^3$. Un réservoir de 603 L fait 0,603 m³, pas 603 m³ **Détection :** $1\ \text{L} = 1\ \text{dm}^3 = 10^{-3}\ \text{m}^3$ ; 603 L = 0,603 m³.

> **Piège 5 — section non parallèle.** Le rapport $k = h'/h$ (et les $k^2$, $k^3$) ne vaut que si le plan de coupe est **parallèle à la base**. Une coupe inclinée ne donne pas une réduction de Thalès **Détection :** le rapport k = h'/h ne vaut que pour une section parallèle à la base.

# Exercices corrigés

## Exercice 1 (×1)

**Énoncé.** La cuve d'un poste de soudure est un cylindre de rayon $r = 0,5\ \text{m}$ et de hauteur $h = 2\ \text{m}$. Quel est son volume en m³ puis en litres ?

**Solution.** C'est un cylindre : $V = \pi r^2 h = \pi \times 0,5^2 \times 2 = \pi \times 0,25 \times 2 = 0,5\pi\ \text{m}^3$. Soit $V \approx 0,5 \times 3,141593 = 1,570796\ \text{m}^3 \approx 1,57\ \text{m}^3$. En litres : $1,570796\ \text{m}^3 = 1570,796\ \text{L} \approx 1570,8\ \text{L}$.

::: demonstration
$V = \pi r^2 h = \pi \times (0,5)^2 \times 2 = 0,5\pi\ \text{m}^3 \approx 1,571\ \text{m}^3 = 1570,8\ \text{L}$.
:::

```python run
import math
r, h = 0.5, 2.0
V = math.pi * r**2 * h
print(f"V = {V:.6f} m³ = {V*1000:.1f} L")          # chemin 1 : m³ puis L
r_dm, h_dm = 5.0, 20.0
print(f"contre-vérif : V = {math.pi*r_dm**2*h_dm:.1f} L")  # chemin 2 : dm dès le départ
```

## Exercice 2 (×2)

**Énoncé.** Un cône de copeaux a pour base un disque de rayon $r = 0,3\ \text{m}$ et pour hauteur $h = 0,9\ \text{m}$. Quel est son volume ? Vérifier qu'il vaut le tiers du cylindre de même base et de même hauteur.

**Solution.** $V_{cône} = \frac{\pi r^2 h}{3} = \frac{\pi \times 0,3^2 \times 0,9}{3} = \frac{0,081\pi}{3} = 0,027\pi\ \text{m}^3 \approx 0,084823\ \text{m}^3 \approx 84,8\ \text{L}$. Le cylindre correspondant vaut $\pi \times 0,09 \times 0,9 = 0,081\pi \approx 0,254469\ \text{m}^3$ : le rapport vaut bien $0,027/0,081 = 1/3$.

::: demonstration
$V_{cône} = \frac{\pi r^2 h}{3}$ et $V_{cyl} = \pi r^2 h$, donc $\frac{V_{cône}}{V_{cyl}} = \frac{1}{3}$ ; avec $r = 0,3$ m, $h = 0,9$ m : $V_{cône} = 0,027\pi \approx 0,0848\ \text{m}^3 = 84,8\ \text{L}$.
:::

```python run
import math
r, h = 0.3, 0.9
V_cone = math.pi * r**2 * h / 3
V_cyl  = math.pi * r**2 * h
print(f"V cône = {V_cone:.6f} m³ = {V_cone*1000:.1f} L")
print(f"V cylindre = {V_cyl:.6f} m³ ; rapport = {V_cone/V_cyl:.6f} (= 1/3)")
```

## Exercice 3 (×3)

**Énoncé.** Une sphère de décoration (type ballon de baudruche gonflé) a un rayon $r = 0,5\ \text{m}$. Calculer l'aire de la sphère (en m²) et le volume de la boule (en m³ puis en L).

**Solution.** Aire : $S = 4\pi r^2 = 4\pi \times 0,5^2 = 4\pi \times 0,25 = \pi\ \text{m}^2 \approx 3,141593\ \text{m}^2 \approx 3,14\ \text{m}^2$. Volume : $V = \frac{4}{3}\pi r^3 = \frac{4}{3}\pi \times 0,125 = \frac{\pi}{6}\ \text{m}^3 \approx 0,523599\ \text{m}^3 = 523,599\ \text{L} \approx 523,6\ \text{L}$.

::: demonstration
$S = 4\pi r^2 = 4\pi(0,5)^2 = \pi \approx 3,1416\ \text{m}^2$ ; $V = \frac{4}{3}\pi r^3 = \frac{4}{3}\pi(0,5)^3 = \frac{\pi}{6} \approx 0,5236\ \text{m}^3 = 523,6\ \text{L}$.
:::

```python run
import math
r = 0.5
S = 4 * math.pi * r**2
V = 4/3 * math.pi * r**3
print(f"S = {S:.6f} m² ; V = {V:.6f} m³ = {V*1000:.1f} L")
# contre-vérif : formules littérales évaluées symboliquement avec fractions
from fractions import Fraction
Vf = Fraction(4,3) * math.pi * Fraction(1,2)**3
print(f"contre-vérif (Fraction) : V = pi/6 = {float(Vf):.6f} m³")
```

## Exercice 4 (×4, pivot atelier)

**Énoncé.** On remplit le réservoir de l'exemple travaillé ($V \approx 603,186\ \text{L}$) avec un débit de $25\ \text{L/min}$. Quelle est la durée de remplissage, en minutes puis en minutes et secondes ?

**Solution.** $t = V/d = 603,186/25 = 24,12744\ \text{min}$. Partie entière : 24 min ; reste $0,12744 \times 60 = 7,6464\ \text{s} \approx 8\ \text{s}$. Durée : environ **24 min 8 s**.

::: demonstration
$t = \frac{V}{d} = \frac{603,186}{25} = 24,12744\ \text{min} = 24\ \text{min} + 0,12744 \times 60\ \text{s} \approx 24\ \text{min}\ 8\ \text{s}$.
:::

```python run
V_L, d = 603.186, 25.0            # L et L/min
t_min = V_L / d
print(f"t = {t_min:.5f} min")
minutes = int(t_min)
secondes = (t_min - minutes) * 60
print(f"soit {minutes} min {secondes:.4f} s")          # chemin 1 : min -> min+s
# chemin 2 : tout en mL et secondes (25 L/min = 25000 mL/min = 25000/60 mL/s)
V_mL = 603186.0
t_s = V_mL / (25000/60)
print(f"contre-vérif : t = {t_s:.4f} s = {int(t_s//60)} min {t_s%60:.4f} s")
```

## Exercice 5 (×3)

**Énoncé.** Une trémie de fraiseuse a la forme d'une pyramide à base carrée de côté $6\ \text{cm}$ et de hauteur $10\ \text{cm}$. Quel volume de copeaux peut-elle contenir (en cm³ puis en mL) ?

**Solution.** Aire de la base : $B = 6 \times 6 = 36\ \text{cm}^2$. Volume : $V = \frac{B h}{3} = \frac{36 \times 10}{3} = \frac{360}{3} = 120\ \text{cm}^3$. Or $1\ \text{cm}^3 = 1\ \text{mL}$ : la trémie contient **120 mL** de copeaux.

::: demonstration
$V = \frac{B h}{3} = \frac{36 \times 10}{3} = 120\ \text{cm}^3 = 120\ \text{mL}$ (car $1\ \text{cm}^3 = 1\ \text{mL}$).
:::

```python run
B = 6 * 6          # cm²
h = 10.0           # cm
V = B * h / 3
print(f"V = {V:.1f} cm³ = {V:.1f} mL")
# contre-vérif : pyramide = 1/3 du pavé englobant 6 x 6 x 10
print(f"contre-vérif : pavé = {6*6*10} cm³, tiers = {6*6*10/3:.1f} cm³")
```

## Exercice 6 (×4, pivot atelier)

**Énoncé.** Un cône de fraisage a un rayon de base $R = 30\ \text{mm}$ et une hauteur totale $H = 80\ \text{mm}$. On le coupe par un plan parallèle à la base situé à $h = 20\ \text{mm}$ du sommet. Calculer le volume du cône tronqué restant (en mm³ puis en cm³).

**Solution.** Par Thalès (chapitre 10), le rayon de la section vaut $r = R \times \frac{h}{H} = 30 \times \frac{20}{80} = 30 \times 0,25 = 7,5\ \text{mm}$ (coefficient $k = 0,25$). Volume du grand cône : $V_G = \frac{\pi R^2 H}{3} = \frac{\pi \times 900 \times 80}{3} = 24000\pi\ \text{mm}^3$. Volume du petit cône coupé : $V_P = \frac{\pi r^2 h}{3} = \frac{\pi \times 56,25 \times 20}{3} = 375\pi\ \text{mm}^3$. Le tronqué vaut $V = V_G - V_P = 23625\pi\ \text{mm}^3 \approx 74220,1\ \text{mm}^3 = 74,2\ \text{cm}^3$.

::: demonstration
$k = h/H = 20/80 = 0,25$ donc $r = kR = 7,5$ mm. $V = \frac{\pi R^2 H}{3} - \frac{\pi (kR)^2 (kH)}{3} = \frac{\pi R^2 H}{3}(1 - k^3) = 24000\pi \times (1 - 0,25^3) = 23625\pi \approx 74220,1\ \text{mm}^3 = 74,2\ \text{cm}^3$.
:::

```python run
import math
R, H, h = 30.0, 80.0, 20.0
k = h / H
r = k * R
V_G = math.pi * R**2 * H / 3
V_P = math.pi * r**2 * h / 3
print(f"k = {k}, r = {r} mm")
print(f"V tronqué (soustraction) = {V_G - V_P:.1f} mm³ = {(V_G-V_P)/1000:.2f} cm³")
# chemin 2 : formule k³ directe
V_k3 = V_G * (1 - k**3)
print(f"contre-vérif (1-k³) : {V_k3:.1f} mm³ ; écart = {abs(V_k3-(V_G-V_P)):.2e} mm³")
```

## Exercice 7 (×5, généralisation)

**Énoncé.** Soit une pyramide de base d'aire $B$ et de hauteur $h$, coupée par un plan parallèle à la base à la distance $h'$ du sommet. Montrer que le volume du petit solide au sommet vaut $k^3 V$ avec $k = h'/h$, puis l'appliquer à $B = 100\ \text{cm}^2$, $h = 12\ \text{cm}$, coupe à mi-hauteur.

**Solution.** La section est une réduction de la base de coefficient $k = h'/h$ (Thalès, chapitre 10) : son aire vaut $B' = k^2 B$ et la hauteur du petit solide vaut $h' = k h$. Donc $V' = \frac{B' h'}{3} = \frac{k^2 B \times k h}{3} = k^3 \frac{B h}{3} = k^3 V$. Application : $k = 0,5$, $V = \frac{100 \times 12}{3} = 400\ \text{cm}^3$, donc $V' = 0,5^3 \times 400 = 0,125 \times 400 = 50\ \text{cm}^3$. Vérification directe : $B' = 0,25 \times 100 = 25\ \text{cm}^2$, $h' = 6\ \text{cm}$, $V' = \frac{25 \times 6}{3} = 50\ \text{cm}^3$.

::: demonstration
$V' = \frac{B' h'}{3} = \frac{(k^2 B)(k h)}{3} = k^3 \frac{B h}{3} = k^3 V$ ; avec $k = 0,5$, $V = 400\ \text{cm}^3$ : $V' = 0,125 \times 400 = 50\ \text{cm}^3$ (et $B' = 25\ \text{cm}^2$, $h' = 6$ cm redonnent $\frac{25 \times 6}{3} = 50$).
:::

```python run
B, h, k = 100.0, 12.0, 0.5
V = B * h / 3
V_prime = k**3 * V
print(f"V = {V:.1f} cm³ ; V' = k³ V = {V_prime:.1f} cm³")
# contre-vérif : on recalcule la section directement (B' = k²B, h' = kh)
Bp, hp = k**2 * B, k * h
print(f"contre-vérif : B' = {Bp} cm², h' = {hp} cm, V' = {Bp*hp/3:.1f} cm³")
```

# Ce qu'il faut retenir

- Un volume s'exprime en **m³** (SI) ; la capacité en **L** avec $1\ \text{L} = 1\ \text{dm}^3 = 10^{-3}\ \text{m}^3$.
- Cylindre : $V = \pi r^2 h$ ; cône et pyramide : $V = \frac{B h}{3}$ (le tiers !) ; boule : $V = \frac{4}{3}\pi r^3$, sphère : $S = 4\pi r^2$.
- Section par un plan **parallèle à la base** : réduction de coefficient $k = h'/h$ ; aire ×$k^2$, volume ×$k^3$ (Thalès, chapitre 10).
- Toujours vérifier les unités avant de calculer (tout convertir en m, ou tout en cm) ; le résultat porte une unité.

# Récapitulatif / antisèche

| Solide | Formule du volume | Formule de la surface | Unité SI |
|---|---|---|---|
| Pavé (L, l, h) | $V = L l h$ | $S = 2(Ll+Lh+lh)$ | m³, m² |
| Cylindre (r, h) | $V = \pi r^2 h$ | latérale : $2\pi r h$ | m³, m² |
| Cône (r, h) | $V = \frac{\pi r^2 h}{3}$ | latérale : $\pi r g$, $g=\sqrt{r^2+h^2}$ | m³, m² |
| Pyramide (B, h) | $V = \frac{B h}{3}$ | — | m³ |
| Boule (r) | $V = \frac{4}{3}\pi r^3$ | sphère : $S = 4\pi r^2$ | m³, m² |
| Section // base | $V' = k^3 V$ | $S' = k^2 S$, $k = h'/h$ | — |

| Conversion | Équivalence |
|---|---|
| 1 m³ | 1000 L = 10⁶ cm³ |
| 1 L | 1 dm³ = 1000 cm³ = 1000 mL |
| 1 cm³ | 1 mL |

# Ressources et liens

- Programme de mathématiques cycle 4, classe de 3e : [éduscol — enseigner au cycle 4](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- Unités SI (m³, litre accepté) : [BIPM — brochure SI](https://www.bipm.fr/fr/publications/si-brochure/)
- Chapitre précédent : [trigonométrie, cosinus](11-trigonometrie-cosinus.md) · [Thalès](10-theoreme-de-thales.md)
- Chapitre suivant : [transformations, rotation](13-transformations-rotation.md)
- Annuaire des ressources du parcours : [ressources](../../mathematiques/parcours/ressources.md)
- Exercices d'entraînement : [Mathovore 3e — géométrie dans l'espace](https://mathovore.fr/geometrie-dans-l-espace-et-sections-cours-maths-301)
