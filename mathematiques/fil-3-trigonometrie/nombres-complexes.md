---
titre: Nombres complexes : un point du plan qu'on peut multiplier
niveau: intermediaire
tags: [terminale, complexes, forme algébrique, module, argument, forme exponentielle, vibrations]
ordre: 4
resume: La forme algébrique a + ib, le module et l'argument, la forme exponentielle reiθ, puis les complexes comme outil des vibrations : une sinusoïde devient une flèche.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [formules d'addition](formules-addition.md) · [radians et cercle trigonométrique](radians-cercle-trigo.md) · second degré (fil 1) · **Sert à** : [changement de base : multiplier par eⁱᶿ](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (fil 2) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

# Ce que la notion représente

Un nombre complexe $z = a + ib$ est un **point du plan** (ou une flèche depuis l'origine) : $a$ se lit sur l'axe horizontal, $b$ sur l'axe vertical. Sa nouveauté : on sait le **multiplier**. Et multiplier deux complexes, c'est multiplier leurs longueurs et **additionner leurs angles**.

```mermaid
flowchart TB
    Z["z = a + ib<br/>point (a ; b)"] --> M["Module<br/>r = √(a² + b²)<br/>longueur"]
    Z --> A["Argument θ<br/>angle de la flèche"]
    M --> E["Forme exp.<br/>z = r·eⁱᶿ"]
    A --> E
    E --> P["Produit z₁·z₂<br/>longueurs ×<br/>angles +"]
```

Le nombre $i$ vérifie $i^2 = -1$. Géométriquement, multiplier par $i$ fait tourner d'un quart de tour : $1 \to i \to -1 \to -i \to 1$.

> **À retenir** : un complexe a deux écritures. La forme **algébrique** $a + ib$ sert à additionner ; la forme **exponentielle** $r e^{i\theta}$ sert à multiplier et à tourner.

# Les formules

**Forme algébrique** $z = a + ib$ ($a$ partie réelle, $b$ partie imaginaire) :

$$(a + ib) + (c + id) = (a + c) + i(b + d) \qquad (a + ib)(c + id) = (ac - bd) + i(ad + bc)$$

$$\bar{z} = a - ib \ (\text{conjugué}) \qquad z\,\bar{z} = a^2 + b^2 \qquad \frac{z_1}{z_2} = \frac{z_1\,\bar{z_2}}{|z_2|^2}$$

**Module, argument, forme exponentielle** :

$$|z| = r = \sqrt{a^2 + b^2} \qquad \cos\theta = \frac{a}{r}, \ \sin\theta = \frac{b}{r} \qquad z = r\,e^{i\theta} = r(\cos\theta + i\sin\theta)$$

$$r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)} \qquad \left(r e^{i\theta}\right)^n = r^n e^{in\theta} \ (\text{Moivre})$$

**Équation du second degré** à coefficients réels avec $\Delta < 0$ : deux racines complexes conjuguées

$$z_{1,2} = \frac{-b \pm i\sqrt{-\Delta}}{2a}$$

| Notion | Signification | Exemple GMP |
|---|---|---|
| $a + ib$ | coordonnées du point | position dans le plan d'une pièce |
| $\lvert z \rvert$ | longueur de la flèche | amplitude d'une vibration |
| $\arg z = \theta$ | angle de la flèche | phase d'une vibration, angle d'un bras |
| $e^{i\theta}$ | rotation de $\theta$ | changement de repère, rotation d'une pièce |

En classe : les complexes sont au programme de l'option **maths expertes** de Terminale, puis du BUT (électricité, vibrations, repères).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Formules<br/>d'addition (Tle)"] --> N["Complexes (Tle)<br/>a + ib et r·eⁱᶿ"]
    S["Second degré<br/>Δ < 0 (fil 1)"] --> N
    N --> E1["Rotations (fil 2)<br/>× eⁱᶿ = tourner"]
    N --> E2["Vibrations (BUT)<br/>une sinusoïde<br/>= une flèche"]
```

Les formules d'addition étaient longues ; avec les complexes elles tiennent en une ligne : $e^{ia} \cdot e^{ib} = e^{i(a + b)}$. Développer les deux côtés redonne exactement $\cos(a + b)$ et $\sin(a + b)$. Le second degré gagne aussi : quand $\Delta < 0$, l'équation a quand même deux solutions, complexes.

# Exemple travaillé

Soit $z_1 = 3 + 4i$ et $z_2 = 1 - 2i$.

1. **Somme** : $z_1 + z_2 = 4 + 2i$.

2. **Produit** :

   $$z_1 z_2 = 3 - 6i + 4i - 8i^2 = 3 + 8 - 2i = 11 - 2i$$

3. **Quotient** (multiplier par le conjugué du dénominateur) :

   $$\frac{z_1}{z_2} = \frac{(3 + 4i)(1 + 2i)}{(1 - 2i)(1 + 2i)} = \frac{3 + 6i + 4i + 8i^2}{1 + 4} = \frac{-5 + 10i}{5} = -1 + 2i$$

4. **Vérification** : $(-1 + 2i)(1 - 2i) = -1 + 2i + 2i - 4i^2 = 3 + 4i$ ✓.

5. **Module** : $|z_1| = \sqrt{9 + 16} = 5$ et $|z_2| = \sqrt{5}$. Puis $|z_1 z_2| = |11 - 2i| = \sqrt{125} = 5\sqrt{5}$ : les modules se multiplient ✓.

# Pièges classiques

> **Piège classique** : oublier que $i^2 = -1$. Dans $(3 + 4i)(1 - 2i)$, le terme $4i \times (-2i) = -8i^2 = +8$ change de signe. C'est l'erreur la plus fréquente des calculs de produits.

> **Piège n°2** : calculer l'argument par $\arctan(b/a)$ quand $a < 0$. Pour $z = -2 + 2i$, $\arctan(2/(-2)) = -45°$, alors que la flèche pointe en haut à gauche : l'argument est $135°$. On lit l'angle avec $\cos\theta = a/r$ **et** $\sin\theta = b/r$, et on vérifie le quadrant sur un dessin.

> **Piège n°3** : écrire $|a + ib| = a + b$. Le module est une longueur (Pythagore) : $|3 + 4i| = 5$, pas 7.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Second degré avec Δ < 0

Résoudre dans $\mathbb{C}$ l'équation $z^2 + 2z + 5 = 0$.

**Solution**

1. **Discriminant** : $\Delta = 4 - 20 = -16 < 0$, donc $\sqrt{-\Delta} = 4$.

2. **Racines** :

   $$z_{1,2} = \frac{-2 \pm 4i}{2} = -1 \pm 2i$$

3. **Vérification** pour $-1 + 2i$ : $(-1 + 2i)^2 = 1 - 4i - 4 = -3 - 4i$, puis $-3 - 4i + 2(-1 + 2i) + 5 = 0$ ✓.

## Exercice 2 — Forme exponentielle et puissance

Soit $z = -2 + 2i$.

1. Donner le module et un argument de $z$, puis sa forme exponentielle.
2. En déduire $z^3$ sous forme exponentielle, puis algébrique. Vérifier par le calcul direct.

**Solution**

1. **Module et argument** : $r = \sqrt{4 + 4} = 2\sqrt{2}$.

   $$\cos\theta = \frac{-2}{2\sqrt{2}} = -\frac{\sqrt{2}}{2} \qquad \sin\theta = \frac{\sqrt{2}}{2}$$

   Donc $\theta = \frac{3\pi}{4}$ (135°) et $z = 2\sqrt{2}\,e^{i\,3\pi/4}$.

2. **Puissance** (Moivre), avec $\frac{9\pi}{4} = 2\pi + \frac{\pi}{4}$ :

   $$z^3 = (2\sqrt{2})^3\,e^{i\,9\pi/4} = 16\sqrt{2}\,e^{i\pi/4} = 16\sqrt{2}\left(\frac{\sqrt{2}}{2} + i\frac{\sqrt{2}}{2}\right) = 16 + 16i$$

   **Calcul direct** : $z^2 = 4 - 8i + 4i^2 = -8i$, puis $z^3 = -8i(-2 + 2i) = 16i - 16i^2 = 16 + 16i$ ✓.

## Exercice 3 — Deux vibrations en une flèche (exercice pivot : maintenance)

**Énoncé.** On reprend les deux vibrations de l'exercice 3 des [formules d'addition](formules-addition.md) : $x_1(t) = 3\cos(\omega t)$ et $x_2(t) = 4\sin(\omega t)$ (µm). On représente une vibration $R\cos(\omega t + \varphi)$ par la flèche complexe $R\,e^{i\varphi}$ (son « amplitude complexe »).

1. Donner l'amplitude complexe de $x_1$, puis celle de $x_2$ (on écrira $\sin(\omega t) = \cos(\omega t - 90°)$).
2. Additionner les deux flèches et en déduire l'amplitude et la phase de la vibration totale.
3. Comparer avec le calcul trigonométrique : qu'a-t-on gagné ?

**Solution**

1. **Flèches** : $x_1 = 3\cos(\omega t)$ donne la flèche $3$. $x_2 = 4\cos(\omega t - 90°)$ donne la flèche $4\,e^{-i\pi/2} = -4i$.

2. **Somme** : $3 - 4i$, de module $\sqrt{9 + 16} = 5$. Son argument $\varphi$ vérifie $\cos\varphi = 0{,}6$ et $\sin\varphi = -0{,}8$, soit $\varphi \approx -53{,}1°$.

   $$x(t) = 5\cos(\omega t - 53{,}1°)$$

   Amplitude **5 µm**, comme avec les formules d'addition.

3. **Ce qu'on gagne** : le même résultat, mais avec une simple addition de deux flèches au lieu d'une formule à développer. **C'est pour cela qu'en électricité et en vibrations on travaille en complexes** : une somme de sinusoïdes de même fréquence devient une somme de points du plan, et la phase se lit directement comme un angle.

# Ce qu'il faut retenir

- Un point du plan qu'on sait multiplier :
  - $\boldsymbol{z = a + ib}$, avec $\boldsymbol{i^2 = -1}$
- Module (longueur), argument (angle), forme exponentielle :
  - $\boldsymbol{|z| = \sqrt{a^2 + b^2}}$
  - $\boldsymbol{z = r\,e^{i\theta}}$
- Multiplier : modules multipliés, arguments additionnés. Diviser : multiplier par le conjugué.
  - $\boldsymbol{r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}}$
- $\Delta < 0$ : deux racines complexes conjuguées.
  - $\boldsymbol{z_{1,2} = \dfrac{-b \pm i\sqrt{-\Delta}}{2a}}$
- Image mentale : la flèche qui s'allonge et tourne.
- En GMP : vibrations et phases, électricité, rotations et changements de repère.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Multiplier ou diviser | développer avec $i^2 = -1$ ; conjugué au dénominateur | Exemple travaillé |
| Passer en forme exponentielle | $r = \sqrt{a^2 + b^2}$, $\theta$ par $\cos\theta$ et $\sin\theta$ | Exercice 2 |
| Calculer une puissance | Moivre : $r^n e^{in\theta}$ | Exercice 2 |
| Résoudre avec $\Delta < 0$ | $\frac{-b \pm i\sqrt{-\Delta}}{2a}$ | Exercice 1 |
| Additionner des vibrations | additionner les amplitudes complexes | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Nombres complexes, forme algébrique](https://www.youtube.com/results?search_query=yvan+monka+nombres+complexes+forme+alg%C3%A9brique)
- [Yvan Monka — Forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=yvan+monka+forme+exponentielle+complexe)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
