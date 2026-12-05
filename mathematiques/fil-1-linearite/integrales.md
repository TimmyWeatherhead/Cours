---
titre: Intégrales : de la vitesse à la distance, de la puissance à l'énergie
niveau: intermediaire
tags: [terminale, intégrale, primitive, aire, énergie, volume]
ordre: 6
resume: L'intégrale comme limite d'une somme — additionner ce qui varie — le chemin inverse de la dérivation, jusqu'aux intégrales doubles du BUT.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [dérivation](derivation-vitesse.md) · [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : fonctions de plusieurs variables (F311), courbes (F411), calcul intégral (F211, BUT) — travail, énergie, volumes, centres de gravité

# Ce que la notion représente

Dériver, c'est descendre : position → vitesse → accélération. Intégrer, c'est **remonter** : additionner la vitesse instantanée pour retrouver la distance.

```mermaid
flowchart LR
    A["Aire sous la courbe<br/>de a à b"] --> B["1 rectangle<br/>(approximation grossière)"] --> C["10 rectangles"] --> D["1000 rectangles"] --> E["= l'intégrale<br/>(l'erreur tend vers 0)"]
```

La vitesse varie à chaque instant : impossible de multiplier "vitesse × temps". L'intégrale découpe le temps en tranches minuscules, multiplie dans chaque tranche, et **additionne** — quand les tranches deviennent infiniment fines, le résultat devient exact.

```mermaid
flowchart LR
    V["vitesse v(t)"] -- "intègre ↑" --> X["distance x(t)"]
    X -- "dérive ↓" --> V
    P["puissance P(t)"] -- "intègre ↑" --> W["énergie W = ∫ P dt"]
```

> **À retenir** : l'intégrale **additionne un flux qui varie**. Distance = ∫ vitesse, énergie = ∫ puissance, volume = ∫ aires.

# La formule

$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a) \quad \text{où } F' = f \text{ (primitive de } f\text{)}$$

$$\int_a^b x^n\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}\right]_a^b \qquad \int_a^b e^{kt}\,\mathrm{d}t = \left[\frac{e^{kt}}{k}\right]_a^b \qquad \int_a^b \cos t\,\mathrm{d}t = [\sin t]_a^b$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\int_a^b$ | "somme de $a$ à $b$" | de $t = 0$ à $t = 10$ min |
| $f(x)\,\mathrm{d}x$ | le flux à additionner (valeur × tranche) | vitesse × durée |
| $F$ | primitive : la fonction dont $f$ est la dérivée | la position quand $f$ est la vitesse |
| $F(b) - F(a)$ | le résultat de la somme | distance parcourue, énergie consommée |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Dérivation : descendre<br/>position → vitesse → accélération"] --> N["Intégration : remonter<br/>accélération → vitesse → position"] --> E1["Fonctions de plusieurs<br/>variables (F311, BUT)"]
    N --> E2["Intégrales doubles et triples :<br/>volumes, centres de gravité"]
    N --> E3["Courbes : longueur d'arc<br/>(F411, BUT)"]
```

La dérivation du chapitre [dérivation-vitesse](derivation-vitesse.md) donnait la vitesse instantanée. L'intégrale est **l'opération inverse** — et le théorème fondamental ci-dessus est ce qui rend le calcul praticable : pas besoin d'additionner une infinité de rectangles, il suffit de connaître une primitive. C'est le maillon qui prépare les intégrales doubles/triples de la fiche F311 (volumes, centres de gravité) et la longueur d'arc de la fiche F411.

# Exemple travaillé

La vitesse d'un plateau est $v(t) = 6t - 0{,}3t^2$ (m/min) pendant 10 min.

1. **Primitive** : $X(t) = 3t^2 - 0{,}1t^3$ (on vérifie : $X'(t) = 6t - 0{,}3t^2$ ✓).
2. **Distance parcourue** :

$$\int_0^{10} v(t)\,\mathrm{d}t = X(10) - X(0) = 300 - 100 = 200 \text{ m}$$

3. **Vérification par rectangles** : 2 rectangles de 5 min, de hauteurs $v(2{,}5) \approx 13{,}1$ et $v(7{,}5) \approx 28{,}1$ m/min, donnent $5 \times (13{,}1 + 28{,}1) \approx 206$ m. Avec plus de rectangles, la somme se rapproche de 200 m.

# Pièges classiques

> **Piège classique** : oublier de diviser par le nouvel exposant. $\int t^2\,\mathrm{d}t = \frac{t^3}{3}$, pas $t^3$. Le réflexe : dériver le résultat pour vérifier qu'on retrouve l'intégrande.

> **Piège n°2** : oublier le facteur $\frac{1}{k}$ pour l'exponentielle. $\int e^{kt}\,\mathrm{d}t = \frac{e^{kt}}{k}$, pas $e^{kt}$ — et pour $k < 0$ (décroissance), ne pas perdre le signe.

> **Piège n°3** : intégrer une vitesse qui change de signe sans découper. Si $v(t)$ devient négative, $\int v\,\mathrm{d}t$ donne le **déplacement** (avec recul), pas la **distance** parcourue : il faut intégrer $|v(t)|$ en découpant aux changements de signe.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Primitives de base

Trouver une primitive de : $f(x) = x^3$ ; $g(t) = e^{-0{,}5t}$ ; $h(t) = 4\cos t$.

**Solution**

- $F(x) = \dfrac{x^4}{4}$ (vérif : $F' = x^3$ ✓)
- $G(t) = -2\,e^{-0{,}5t}$ (vérif : $G' = -2 \times (-0{,}5)\,e^{-0{,}5t} = e^{-0{,}5t}$ ✓)
- $H(t) = 4\sin t$

## Exercice 2 — Énergie d'un cycle de presse (exercice pivot : bilan énergétique)

**Énoncé.** La puissance absorbée d'une presse pendant un cycle de 8 s suit $P(t) = 15\,e^{-t/2}$ (kW).

1. Énergie consommée sur le cycle complet (0 à 8 s), en kJ.
2. La facturation se fait en kWh : convertir ($1$ kWh $= 3\,600$ kJ) et estimer le coût pour 10 000 cycles à 0,15 €/kWh.
3. Le motoriste annonce "15 kW × 8 s = 120 kJ par cycle". Critiquer.

**Solution**

1. $\int_0^8 15\,e^{-t/2}\,\mathrm{d}t = 15 \times [-2\,e^{-t/2}]_0^8 = 30\,(1 - e^{-4}) \approx 29{,}45$ kJ.
2. $29{,}45/3600 \approx 0{,}00818$ kWh par cycle → 81,8 kWh pour 10 000 cycles → **≈ 12,3 €**.
3. C'est environ 4 fois trop : la puissance **décroît exponentiellement**, elle ne reste pas à 15 kW pendant les 8 s. Multiplier le pic par la durée surestime de $120 - 29{,}45 \approx 90{,}5$ kJ par cycle, soit environ 250 kWh sur 10 000 cycles. Intégrer $P(t)$ au lieu de multiplier le pic par la durée, c'est précisément le rôle de l'intégrale.

# Ce qu'il faut retenir

- $\int_a^b f = F(b) - F(a)$ avec $F' = f$ : intégrer = dériver à l'envers.
- Image mentale : l'aire sous la courbe découpée en rectangles de plus en plus fins.
- En mécanique : $\text{distance} = \int v$, $\text{énergie} = \int P$, $\text{volume} = \int A$.
- Vitesse négative → intégrer la valeur absolue pour une distance.
- Au BUT : intégrales doubles/triples (F311) pour volumes et centres de gravité, longueur d'arc (F411).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Intégrer une puissance | $\int x^n\,\mathrm{d}x = \frac{x^{n+1}}{n+1}$ | La formule |
| Intégrer une exponentielle | $\int e^{kt}\,\mathrm{d}t = \frac{e^{kt}}{k}$ | La formule |
| Distance à partir d'une vitesse | $x = \int v\,\mathrm{d}t$ | Exemple travaillé |
| Énergie à partir d'une puissance | $W = \int P\,\mathrm{d}t$ | Exercice 2 |
| Vérifier une primitive | dériver le résultat | Pièges classiques |

# Ressources et liens

- [Yvan Monka — Intégrales (Tle)](https://www.youtube.com/results?search_query=yvan+monka+int%C3%A9grales+terminale)
- [Yvan Monka — Primitives](https://www.youtube.com/results?search_query=yvan+monka+primitives+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
