---
id: Timmy-PHY-3EM-MES-010
titre: Mesurer : incertitudes, unités SI et ordres de grandeur
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, mesure, incertitude, unité SI, préfixes, écriture scientifique, ordre de grandeur]
ordre: 10
resume: Toute mesure a une incertitude (ex. : 10,0 ± 0,5 cm). Les grandeurs du SI s'écrivent avec leurs unités (m, kg, s, A, K, mol, cd) et leurs préfixes (k, M, m, µ…). L'écriture scientifique a × 10ⁿ sépare l'ordre de grandeur de la valeur ; l'ordre de grandeur d'un nombre est la puissance de 10 la plus proche. C'est le socle de toutes les mesures de l'atelier (pied à coulisse, manomètre, compteur).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Aboutissement du fil 2** · **Vient de** : [maths ch. 3 : puissances, préfixes, écriture scientifique](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md), [matière](01-constitution-matiere-masse-volumique.md), [mouvement](02-mouvement-vitesse-referentiel.md), [forces](03-forces-poids-equilibre.md), [énergie](04-energie-formes-transferts.md), [électricité](05-circuits-electriques-loi-ohm.md), [ondes](06-ondes-signaux-lumiere.md), [pression](07-changements-etat-pression.md), [solutions](08-melanges-solutions-concentration.md), [réactions](09-transformations-chimiques-bilan.md) · **Sert à** : toutes les mesures du lycée (incertitudes de type A et B)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · démarches scientifiques : mesurer des grandeurs physiques, interpréter des résultats, ordres de grandeur

> **Au-delà du programme** · Le programme de 3ème demande de mesurer et d'interpréter, sans calcul d'incertitude.

# Ce que la notion représente

## Une mesure n'est jamais exacte

Avec une règle graduée en millimètres, tu mesures une pièce : le trait tombe entre 10,0 cm et 10,1 cm. Tu écris : $L = 10{,}0 \pm 0{,}5\,cm$ (ou « environ 10 cm »). Le résultat d'une mesure s'écrit toujours avec une **incertitude** : $G = g \pm u$, où $g$ est la valeur mesurée et $u$ l'incertitude (même unité). Ici, la vraie valeur est entre 9,5 cm et 10,5 cm.

::: facile
Une mesure s'écrit : **valeur ± incertitude**, avec la même unité.
Exemple : L = 10,0 ± 0,5 cm. La vraie valeur est entre 9,5 et 10,5 cm.
:::

## Le SI : 7 unités de base

Pour comparer des mesures, tout le monde utilise le **Système international** (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units) : **mètre (m), kilogramme (kg), seconde (s), ampère (A), kelvin (K), mole (mol), candela (cd)**. Toutes les autres unités (N, J, W, Pa, V, Ω, Hz…) en dérivent.

## Préfixes et écriture scientifique

Les préfixes du SI multiplient par des puissances de 10 : kilo (k, 10³), méga (M, 10⁶), giga (G, 10⁹), milli (m, 10⁻³), micro (µ, 10⁻⁶), nano (n, 10⁻⁹). Exemples : 1 km = 1000 m ; 1 ms = 0,001 s ; 1 MHz = 10⁶ Hz.

L'**écriture scientifique** d'un nombre s'écrit $a \times 10^n$ avec $1 \leq a < 10$ : $47\,700 = 4{,}77 \times 10^4$ ; $0{,}003 = 3 \times 10^{-3}$ ([maths ch. 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)).

## L'ordre de grandeur

L'**ordre de grandeur** d'un nombre est la puissance de 10 la plus proche. Règle : avec $a \times 10^n$ ($1 \leq a < 10$), si $a < \sqrt{10} \approx 3{,}16$, l'ordre de grandeur est $10^n$ ; sinon c'est $10^{n+1}$.

- $4{,}77 \times 10^4$ : $4{,}77 > 3{,}16$, donc ordre de grandeur $10^5$.
- $2{,}4 \times 10^{-3}$ : $2{,}4 < 3{,}16$, donc ordre de grandeur $10^{-3}$.

L'ordre de grandeur sert à **vérifier un calcul** : un résultat doit avoir le même ordre de grandeur que l'estimation.

::: facile
Ordre de grandeur = puissance de 10 la plus proche.
4,77 × 10⁴ → 10⁵ (car 4,77 > 3,16).
2,4 × 10⁻³ → 10⁻³ (car 2,4 < 3,16).
Il sert à repérer une grosse erreur de calcul.
:::

```mermaid
flowchart TB
    M["Mesure : valeur g ± incertitude u"] --> U["Unité du SI<br/>m, kg, s, A, K, mol, cd"]
    U --> P["Préfixes : k, M, G, m, µ, n…"]
    P --> E["Écriture scientifique<br/>a × 10ⁿ, 1 ≤ a < 10"]
    E --> O["Ordre de grandeur<br/>puissance de 10 la plus proche"]
    O --> V["Vérifier un résultat"]
```

> **À retenir** : mesurer, c'est donner une valeur **avec son unité et son incertitude** ; le SI donne les unités de référence ; l'ordre de grandeur repère les erreurs grossières.

# Les formules

## Incertitude, écriture scientifique, ordre de grandeur

$$G = g \pm u \quad (u > 0,\ \text{m\^eme unit\'e que } g)$$

$$x = a \times 10^n \quad (1 \leq a < 10)$$

$$\text{ordre de grandeur}(a \times 10^n) = \begin{cases} 10^n & \text{si } a < 3{,}16 \\ 10^{n+1} & \text{si } a \geq 3{,}16 \end{cases}$$

**Ce que cela représente.**

- **Données.** Une éprouvette graduée tous les 5 mL : on lit $V = 40 \pm 2\,mL$. Un atome mesure $1 \times 10^{-10}\,m$. Une année vaut $3{,}15\times 10^7\,s$.
- **Méthode.** L'incertitude de lecture est la moitié de la plus petite graduation (ici 2,5 mL, arrondi à 2 mL). L'écriture scientifique isole la puissance de 10.
- **Résultat.** Ordres de grandeur : atome → $10^{-10}\,m$ ; année → $10^7\,s$ (car $3{,}15 < 3{,}16$... $3{,}15 < 3{,}16$ donc $10^7$ — cas limite !) ; masse d'un carton 12 kg → $10\,kg = 10^1\,kg$ (car $1{,}2 < 3{,}16$).

| Grandeur mesurée | Valeur avec incertitude | Unité SI |
|---|---|---|
| longueur d'une pièce | $L = 10{,}0 \pm 0{,}5$ | cm (0,100 m) |
| masse d'un carton | $m = 12{,}0 \pm 0{,}1$ | kg |
| durée d'un cycle | $t = 6{,}0 \pm 0{,}5$ | s |
| tension du réseau | $U = 230 \pm 10$ | V |

## Le regard du Système international

- **7 unités de base** (BIPM) : m, kg, s, A, K, mol, cd. Le préfixe du kg (kilo) est dans l'unité de base elle-même.
- **Préfixes usuels** (BIPM, https://www.bipm.org/fr/measurement-units/si-prefixes) : G (10⁹), M (10⁶), k (10³), m (10⁻³), µ (10⁻⁶), n (10⁻⁹).
- **Conversions avant le calcul** : $47{,}7\,mm = 47{,}7 \times 10^{-3}\,m = 4{,}77\times 10^{-2}\,m$ ; $3\,min = 180\,s$ ; $2{,}5\,kW = 2500\,W$.

**Règle d'homogénéité.** On ne peut additionner que des grandeurs de même unité, et on convertit **avant** de calculer : $10\,cm + 5\,mm = 100\,mm + 5\,mm = 105\,mm = 10{,}5\,cm$ (mêmes unités d'abord).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Maths ch. 3 :<br/>puissances, préfixes,<br/>écriture scientifique"] --> S["SI : 7 unités de base,<br/>unités dérivées (N, J, W, Pa…)"]
    S --> I["Incertitude :<br/>G = g ± u"]
    S --> O["Ordre de grandeur :<br/>vérification des calculs"]
    I --> T["Mesures, étalonnage, incertitudes<br/>(technologie, ch. 7)"]
    O --> L["Tous les chapitres suivants<br/>(2de, 1re, tle)"]
```

Ce chapitre conclut le fil 2 « grandeurs & mesures » : chaque chapitre précédent a utilisé des unités SI (kg/m³, m/s, N, J, kWh, V, A, W, Hz, Pa, bar, g/L) ; ici, on donne la règle générale : **valeur + unité + incertitude**, conversions de préfixes avant le calcul, ordre de grandeur pour vérifier.

# Exemple travaillé

**Lire un pied à coulisse et vérifier un calcul.** Un pied à coulisse au 1/50 de mm mesure un arbre : $d = 24{,}98 \pm 0{,}02\,mm$. On calcule la vitesse de coupe pour $N = 1200\,tr/min$ avec la formule $V_c = \frac{\pi d N}{1000}$ (formule d'atelier, [maths ch. 6](../mathematiques-3eme/06-equations-calcul-litteral.md)).

**Étape 1, convertir d'abord.** $d = 24{,}98\,mm$ convient à la formule d'atelier (mm). $V_c = \frac{\pi \times 24{,}98 \times 1200}{1000} \approx 94{,}2\,m/min$.

**Étape 2, ordre de grandeur.** $V_c \approx 94\,m/min$ : ordre de grandeur $10^2\,m/min$ (car $9{,}4 \geq 3{,}16$). Le calcul donne $9{,}42\times 10^1$, cohérent ✓. Une valeur de 942 m/min serait fausse (ordre de grandeur $10^3$).

**Étape 3, écrire le résultat avec incertitude.** L'incertitude relative sur $d$ est $\frac{0{,}02}{24{,}98} \approx 0{,}08\,\%$, donc sur $V_c$ aussi : $u \approx 0{,}08\,\% \times 94{,}2 \approx 0{,}08\,m/min$. Résultat : $V_c = 94{,}2 \pm 0{,}1\,m/min$ (arrondi).

```python run
import math
d, u_d, N = 24.98, 0.02, 1200
Vc = math.pi * d * N / 1000
u_Vc = Vc * u_d / d
print(f"Vc = π × {d} × {N} / 1000 = {Vc:.2f} m/min")
print(f"incertitude relative = {u_d}/{d} = {u_d/d*100:.3f} % ; u_Vc ≈ {u_Vc:.2f} m/min")
print(f"ordre de grandeur de {Vc:.1f} : 10^{2 if Vc >= 31.6 else 1}")
```

![1. Le pied à coulisse lit 24,98 mm (incertitude ± 0,02 mm). 2. Le résultat Vc = 94,2 ± 0,1 m/min, ordre de grandeur 10² m/min](img/mesures-exemple-piedacoulisse.svg)

**Sur le graphe.** Le panneau 1 montre la lecture ; le panneau 2 donne le résultat avec son incertitude et son ordre de grandeur.

**Étape 4, interpréter.** On écrit $V_c = 94{,}2 \pm 0{,}1\,m/min$ — jamais « 94,2 m/min » sans incertitude, jamais « environ 90 » sans dire l'incertitude.

# Pièges classiques

> **Piège 1** : écrire une valeur sans unité. « La pièce mesure 25 » ne veut rien dire : 25 quoi ? mm, cm, m ? **Détection :** toute valeur chiffrée d'une grandeur physique a son unité.

> **Piège 2** : écrire une incertitude sans unité ou avec une autre. $L = 10{,}0 \pm 0{,}5\,cm$ ; écrire « ± 0,5 » seul ou « ± 5 mm » mélangé est source d'erreur **Détection :** même unité pour g et u, ou convertir les deux.

> **Piège 3** : confondre préfixe et unité. « 5 k » ne veut rien dire ; « 5 km » oui. Le préfixe s'accole à l'unité **Détection :** toujours préfixe + unité (km, ms, kW, mA).

> **Piège 4** : se tromper de sens dans les préfixes. 1 m = 10³ mm (et non 1 mm = 10³ m) ; 1 s = 10³ ms **Détection :** le préfixe « grand » (k, M) côté unité grande : 1 km = 1000 m ; le préfixe « petit » (m, µ) côté unité petite : 1 m = 1000 mm.

> **Piège 5** : calculer avec des unités mélangées sans convertir. $V_c = \frac{\pi d N}{1000}$ exige $d$ en mm ; si $d = 0{,}025\,m$, le résultat est faux de 10³ **Détection :** convertir avant, ou écrire les unités à chaque ligne.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Écriture scientifique (×1)

Écrire en écriture scientifique : 1. 47 700 ; 2. 0,003 ; 3. 150 000 000 ; puis écrire en notation usuelle : 4. $4{,}5 \times 10^3$ ; 5. $7 \times 10^{-4}$.

**Solution**

1. $4{,}77 \times 10^4$. 2. $3 \times 10^{-3}$. 3. $1{,}5 \times 10^8$. 4. $4500$. 5. $0{,}000\,7$.

::: demonstration

**Données.** Un nombre $x \neq 0$.

**On cherche.** L'écriture $x = a \times 10^n$ avec $1 \leq a < 10$.

**Raisonnement.** On déplace la virgule pour obtenir $a$ entre 1 et 10, et on compte les déplacements : $n$ est ce nombre, positif si la virgule va à gauche.

**Conclusion.** Tout nombre non nul s'écrit de façon unique $a \times 10^n$, $1 \leq a < 10$ ✓.

:::

```python run
for x in (47700, 0.003, 150000000):
    print(f"{x} = {x:.10g} -> {x:.1e}")
print("4,5e3 =", 4.5e3, " ; 7e-4 =", 7e-4)
```

## Exercice 2 — Ordres de grandeur (×2)

Donner l'ordre de grandeur de : 1. $7{,}2 \times 10^3$ ; 2. $2{,}4 \times 10^{-5}$ ; 3. $3{,}5 \times 10^2$ ; 4. $9{,}8 \times 10^{-1}$.

**Solution**

1. $7{,}2 \geq 3{,}16$ → $10^4$. 2. $2{,}4 < 3{,}16$ → $10^{-5}$. 3. $3{,}5 \geq 3{,}16$ → $10^3$. 4. $9{,}8 \geq 3{,}16$ → $10^0 = 1$.

::: demonstration

**Données.** $x = a \times 10^n$, $1 \leq a < 10$.

**On cherche.** La puissance de 10 la plus proche de $x$.

**Raisonnement.** Comparer $a$ à $\sqrt{10} \approx 3{,}16$ (car $10^{0{,}5} = \sqrt{10}$) : si $a \geq \sqrt{10}$, $x$ est plus proche de $10^{n+1}$ ; sinon de $10^n$.

**Conclusion.** Ordre de grandeur = $10^{n+1}$ si $a \geq 3{,}16$, $10^n$ sinon ✓.

:::

```python run
import math
seuil = math.sqrt(10)
for a, n in [(7.2, 3), (2.4, -5), (3.5, 2), (9.8, -1)]:
    og = 10**(n + (1 if a >= seuil else 0))
    print(f"{a}×10^{n} -> ordre de grandeur 10^{n + (1 if a >= seuil else 0)} = {og:g}")
```

## Exercice 3 — Conversions avec préfixes (×3)

Convertir en unité de base SI : 1. $47{,}7\,mm$ en m ; 2. $3\,min$ en s ; 3. $2{,}5\,kW$ en W ; 4. $600\,nm$ en m ; 5. $4{,}2\,g$ en kg.

**Solution**

1. $47{,}7\,mm = 47{,}7 \times 10^{-3}\,m = 4{,}77\times 10^{-2}\,m$. 2. $3\,min = 180\,s$. 3. $2{,}5\,kW = 2500\,W$. 4. $600\,nm = 6{,}00\times 10^{-7}\,m$. 5. $4{,}2\,g = 4{,}2\times 10^{-3}\,kg$.

::: demonstration

**Données.** Les préfixes : k = 10³, m = 10⁻³, n = 10⁻⁹.

**On cherche.** Les conversions.

**Raisonnement.** $x\,\text{(préfixe + unité)} = x \times 10^{p}\,\text{unité}$, avec $p$ l'exposant du préfixe.

**Conclusion.** mm → m : × 10⁻³ ; min → s : × 60 ; kW → W : × 10³ ; nm → m : × 10⁻⁹ ; g → kg : × 10⁻³ ✓.

:::

```python run
print("47,7 mm =", 47.7e-3, "m")
print("3 min =", 3*60, "s")
print("2,5 kW =", 2.5e3, "W")
print("600 nm =", 600e-9, "m")
print("4,2 g =", 4.2e-3, "kg")
```

## Exercice 4 — Incertitude de lecture et vérification d'ordre de grandeur (×4, exercice pivot : métrologie)

On mesure avec un mètre ruban gradué en cm : la longueur d'un convoyeur vaut $L = 3{,}00 \pm 0{,}05\,m$. On mesure sa vitesse de tapis avec un chronomètre au 1/100 s : $v = 0{,}50 \pm 0{,}01\,m/s$.

1. Quelle est la durée $t$ du trajet d'un carton sur le convoyeur, avec son incertitude (formule simplifiée : on admet $u_t/t \approx u_L/L + u_v/v$) ?
2. Vérifier l'ordre de grandeur du résultat.
3. Le [chapitre 2](02-mouvement-vitesse-referentiel.md) donnait t = d/v : ce résultat est-il cohérent ?

**Solution.**

1. $t = \dfrac{L}{v} = \dfrac{3{,}00}{0{,}50} = 6{,}0\,s$. Incertitude relative : $\frac{u_t}{t} \approx \frac{0{,}05}{3{,}00} + \frac{0{,}01}{0{,}50} = 0{,}0167 + 0{,}02 = 0{,}0367 \approx 3{,}7\,\%$, donc $u_t \approx 0{,}22\,s$. Résultat : $t = 6{,}0 \pm 0{,}2\,s$.
2. Ordre de grandeur de 6,0 s : $6{,}0 \geq 3{,}16$, donc $10^1\,s = 10\,s$. Le résultat 6 s est cohérent avec $10^1$ s ✓. (Un résultat de 60 s aurait été suspect.)
3. Oui : [chapitre 2](02-mouvement-vitesse-referentiel.md) donnait $t = d/v = 3/0{,}5 = 6\,s$ ✓.

::: demonstration

**Données.** $t = \dfrac{L}{v}$, incertitudes $u_L$, $u_v$.

**On cherche.** $u_t$.

**Raisonnement.** Pour un quotient, les incertitudes relatives s'ajoutent (en première approximation, cycle 4) :

$$\frac{u_t}{t} \approx \frac{u_L}{L} + \frac{u_v}{v}$$

**Conclusion.** $t = \dfrac{L}{v}$ et $u_t = t \left(\dfrac{u_L}{L} + \dfrac{u_v}{v}\right)$ ✓ (homogène en s).

:::

```python run
L, uL, v, uv = 3.00, 0.05, 0.50, 0.01
t = L / v
ut = t * (uL / L + uv / v)
print(f"t = {L}/{v} = {t} s ; u_t = {t} × ({uL}/{L} + {uv}/{v}) = {ut:.2f} s")
print(f"résultat : t = {t:.1f} ± {ut:.1f} s")
```

![1. Le mètre ruban lit 3,00 m (± 0,05 m) sur le convoyeur. 2. Le résultat : t = 6,0 ± 0,2 s, ordre de grandeur 10¹ s](img/mesures-ex4-convoyeur.svg)

**Sur le graphe.** Le panneau 1 montre la mesure de L ; le panneau 2 le calcul de t avec incertitude et ordre de grandeur.

## Exercice 5 — Ordre de grandeur en lettres, comparaison (×5, synthèse)

Deux grandeurs : $A = a \times 10^p$ et $B = b \times 10^q$ avec $1 \leq a, b < 10$.

1. Montrer que $\dfrac{A}{B} = \dfrac{a}{b} \times 10^{p-q}$.
2. En déduire que l'ordre de grandeur de $A/B$ est $10^{p-q}$, $10^{p-q+1}$ ou $10^{p-q-1}$ selon les valeurs de $a/b$. Préciser quand.
3. Application : comparer la masse d'un carton ($12\,kg$) à la masse d'un atome d'hydrogène ($1{,}67\times 10^{-27}\,kg$). Calculer le rapport et son ordre de grandeur. Combien d'atomes d'hydrogène dans le carton ?

**Solution.**

1. $\dfrac{a \times 10^p}{b \times 10^q} = \dfrac{a}{b} \times 10^{p-q}$ (règles des puissances, [maths ch. 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)).
2. Comme $0{,}1 < \dfrac{a}{b} < 10$, le rapport $A/B$ vaut entre $10^{p-q-1}$ et $10^{p-q+1}$ ; son ordre de grandeur est $10^{p-q}$ si $\dfrac{a}{b} \geq 3{,}16$ ou $\leq 0{,}316$... plus précisément : écrire $\dfrac{a}{b} = c \times 10^r$ avec $1 \leq c < 10$ ; l'ordre de grandeur est $10^{p-q+r}$ ou $10^{p-q+r+1}$ selon $c$ vs 3,16. En pratique : ordre de grandeur du rapport ≈ $10^{p-q}$ à un facteur 10 près.
3. $\dfrac{12}{1{,}67\times 10^{-27}} = 7{,}2\times 10^{27}$. Ordre de grandeur : $7{,}2 \geq 3{,}16$ → $10^{28}$. Un carton de 12 kg contient environ $10^{28}$ atomes d'hydrogène (ordre de grandeur).

::: demonstration

**Théorème.** Pour $A = a \times 10^p$ et $B = b \times 10^q$ :

$$\frac{A}{B} = \frac{a}{b} \times 10^{p-q}$$

**Démonstration.** $\dfrac{a \times 10^p}{b \times 10^q} = \dfrac{a}{b} \times \dfrac{10^p}{10^q} = \dfrac{a}{b} \times 10^{p-q}$ (quotient des puissances de 10). Si $\dfrac{a}{b} = c \times 10^r$ avec $1 \leq c < 10$, alors $\dfrac{A}{B} = c \times 10^{p-q+r}$, et son ordre de grandeur se lit avec la règle du seuil 3,16. **Analyse d'unités** : le rapport de deux grandeurs de même unité est sans unité ✓.

:::

```python run
a, p = 12, 0
b, q = 1.67, -27
rapport = (a / b) * 10**(p - q)
print(f"A/B = {a}/{b} × 10^{p-q} = {rapport:.2e}")
import math
c = a / b
r = 0
while c >= 10:
    c /= 10; r += 1
og = 10**(p - q + r + (1 if c >= math.sqrt(10) else 0))
print(f"ordre de grandeur du rapport : 10^{p-q+r} -> {og:.0e}")
```

# Ce qu'il faut retenir

- Toute mesure s'écrit :
  - $\boldsymbol{G = g \pm u}$ (même unité pour g et u)
- **SI** : 7 unités de base — **m, kg, s, A, K, mol, cd** ; unités dérivées N, J, W, Pa, V, Ω, Hz…
- **Préfixes** : k (10³), M (10⁶), G (10⁹), m (10⁻³), µ (10⁻⁶), n (10⁻⁹) — collés à l'unité (km, ms, kW…).
- **Écriture scientifique** : $\boldsymbol{x = a \times 10^n}$, $1 \leq a < 10$.
- **Ordre de grandeur** : puissance de 10 la plus proche (seuil $a \approx 3{,}16$) — sert à vérifier les calculs.
- Convertir les unités **avant** le calcul, jamais après.
- Image mentale : une mesure = un nombre + une unité + un « ± ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire une mesure | $G = g \pm u$ (même unité) | Les formules |
| Écrire en écriture scientifique | $x = a \times 10^n$, $1 \leq a < 10$ | Exercice 1 |
| Trouver l'ordre de grandeur | seuil 3,16 sur $a$ | Exercice 2 |
| Convertir mm, min, kW, nm, g… | préfixes × 10^p | Exercice 3 |
| Propager une incertitude (quotient) | $\frac{u_t}{t} \approx \frac{u_L}{L} + \frac{u_v}{v}$ | Exercice 4 |
| Comparer deux grandeurs | rapport en écriture scientifique | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [BIPM — préfixes du SI](https://www.bipm.org/fr/measurement-units/si-prefixes)
- [YouTube — écriture scientifique et ordre de grandeur, 3e](https://www.youtube.com/results?search_query=%C3%A9criture+scientifique+ordre+de+grandeur+3%C3%A8me+cours)
- [YouTube — incertitude de mesure, 3e](https://www.youtube.com/results?search_query=incertitude+de+mesure+3%C3%A8me+physique)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
