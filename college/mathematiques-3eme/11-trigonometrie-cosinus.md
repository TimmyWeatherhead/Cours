---
id: Timmy-MAT-3EM-TCOS-001
titre: Trigonométrie : cosinus d'un angle aigu
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, trigonométrie, cosinus, triangle rectangle, pente, échelle, queue d'aronde]
ordre: 11
resume: Dans un triangle rectangle, le cosinus d'un angle aigu est le rapport « côté adjacent sur hypoténuse » — un nombre sans unité entre 0 et 1. Il permet de calculer un côté ou un angle quand on connaît les autres, par exemple la hauteur atteinte par une échelle, ou la pente d'une rampe.
---

> **Fil rouge 3 (géométrie & formes)** · **Vient de** : [Thalès](10-theoreme-de-thales.md) (ch. 10, rapports) et [racines carrées](04-racines-carrees.md) (ch. 4, Pythagore) · **Sert à** : [géométrie dans l'espace](12-geometrie-dans-l-espace.md) (ch. 12) → 2de : sinus, cercle trigonométrique

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · lignes trigonométriques dans le triangle rectangle (cosinus, sinus, tangente) ; ce chapitre traite le cosinus

> **Pour le sinus et la tangente**, aussi au programme de 3ème, voir le cours [Trigonométrie dans le triangle rectangle : cosinus, sinus, tangente](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md).

# Ce que la notion représente

## Le triangle rectangle et ses trois côtés

Dans un triangle rectangle, le côté le plus long, en face de l'angle droit, s'appelle l'**hypoténuse**. Pour un angle aigu $\theta$ donné, les deux autres côtés se répartissent : celui qui **touche** l'angle (autre que l'hypoténuse) est le côté **adjacent** ; celui qui est **en face** est le côté **opposé**.

![Triangle rectangle ABC en B : AB = 4 (adjacent), BC = 3 (opposé), AC = 5 (hypoténuse) ; cos θ = AB/AC = 4/5 = 0,8](img/trigo-triangle.svg)

Le **cosinus** de l'angle $\theta$ est le rapport :

$$\cos\theta = \frac{\text{côté adjacent}}{\text{hypoténuse}}$$

Sur la figure : $\cos\theta = AB/AC = 4/5 = 0{,}8$. Le cosinus est un **nombre sans unité**, toujours compris entre 0 et 1.

::: facile
Triangle rectangle : hypoténuse = plus grand côté.
Pour un angle θ : adjacent (touche θ), opposé (en face).
cos θ = adjacent / hypoténuse, entre 0 et 1, sans unité.
:::

## cos θ dépend de l'angle seul, pas de la taille du triangle

Si on agrandit le triangle (chapitre 10), les trois côtés sont multipliés par le même $k$, donc le rapport adjacent/hypoténuse **ne change pas** : $\cos\theta$ ne dépend que de l'angle $\theta$. C'est pourquoi on peut le lire dans une table (ou avec la calculatrice, touche cos) une fois pour toutes.

![Courbe de cos θ de 0° à 90° : cos 0° = 1, cos 60° = 0,5, cos 90° = 0 ; décroissante](img/trigo-courbe.svg)

**Lecture de la courbe.** $\cos 0° = 1$, $\cos 60° = 0{,}5$, $\cos 90° = 0$ : plus l'angle est grand, plus son cosinus est petit. Entre 0° et 90°, cos θ parcourt tous les nombres de 1 à 0.

::: facile
cos θ ne dépend que de l'angle, pas du triangle.
cos 0° = 1, cos 60° = 0,5, cos 90° = 0.
Plus l'angle est grand, plus cos θ est petit.
:::

## À quoi sert le cosinus ? Deux usages

- **Connaissant un angle et un côté, trouver un autre côté** : adjacent = hypoténuse × cos θ (ou hypoténuse = adjacent / cos θ).
- **Connaissant deux côtés, trouver l'angle** : on calcule cos θ, puis on lit l'angle avec la touche « arccos » (ou cos⁻¹) de la calculatrice.

::: facile
adjacent = hypoténuse × cos θ.
hypoténuse = adjacent ÷ cos θ.
θ = arccos(cos θ) à la calculatrice.
:::

# Les formules

## Le cosinus dans un triangle rectangle

$$\cos\theta = \frac{\text{adjacent}}{\text{hypoténuse}} \qquad\Longrightarrow\qquad \text{adjacent} = \text{hypoténuse} \times \cos\theta$$

et, si $\cos\theta 
eq 0$ :

$$\text{hypoténuse} = \frac{\text{adjacent}}{\cos\theta}$$

**Ce que cela représente.** Le cosinus est un **rapport de deux longueurs** : comme l'échelle de Thalès (ch. 10), c'est un nombre **sans unité** (m/m = 1). Il dit « quelle fraction de l'hypoténuse projette le côté adjacent ».

## Retrouver l'angle : arccos

Si $\cos\theta = c$ avec $0 \leq c \leq 1$, alors $\theta = \arccos(c)$ (touche cos⁻¹ de la calculatrice, en degrés). Exemple : $\cos\theta = 0{,}8$ donne $\theta \approx 36{,}87°$.

## Lien avec Pythagore

Dans un triangle rectangle, $adjacent^2 + opposé^2 = hypoténuse^2$ (chapitre 4). En divisant par $hypoténuse^2$ :

$$\cos^2\theta + \left(\frac{\text{opposé}}{\text{hypoténuse}}\right)^2 = 1$$

ce qui permet de calculer un cosinus à partir du rapport opposé/hypoténuse, sans mesurer l'angle.

## Le regard du Système international

Le cosinus est **sans unité** (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : c'est un rapport de deux longueurs exprimées dans la même unité. Les **angles** se mesurent en **degrés** (°) en 3e ; l'unité du SI pour les angles est le **radian** (rad), vu au lycée : un arc de cercle de rayon $r$ et d'angle $\theta$ (en rad) a pour longueur $r \times \theta$. Une pente en % est aussi un rapport sans unité : 8 % = 0,8 m montés pour 10 m parcourus (rapport vertical/horizontal).

| Formule | Grandeurs | Homogénéité |
|---|---|---|
| $\cos\theta = adjacent/hypoténuse$ | deux longueurs (m) | m/m = 1 : sans unité, entre 0 et 1 ✓ |
| $adjacent = hypoténuse \times \cos\theta$ | hypoténuse en m | m × 1 = m ✓ |
| pente 8 % = 0,08 | vertical/horizontal (m/m) | sans unité ✓ |
| arc = r × θ(rad) | r en m, θ en rad | m × 1 = m ✓ |

::: facile
cos θ = adjacent / hypoténuse : sans unité.
adjacent = hypoténuse × cos θ (m × 1 = m).
θ = arccos(c) en degrés.
Pente % : rapport sans unité. Le radian se voit au lycée.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ch. 10 · Thalès<br/>rapports de longueurs"] --> B["Ch. 11 · Cosinus<br/>adjacent/hypoténuse"]
    B --> C["Ch. 12 · Espace<br/>pyramide, cône"]
    C --> D["Lycée · Cercle<br/>trigonométrique"]
    B --> E["Physique · Travail<br/>d'une force (cos θ)"]
```

Thalès (ch. 10) disait que dans deux triangles semblables, les rapports de côtés sont égaux. Le cosinus précise ce rapport pour l'angle aigu d'un triangle rectangle : il ne dépend que de l'angle. En physique, le travail d'une force inclinée fait intervenir cos θ — exactement le travail $W = F \times d$ de la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md) pour une force inclinée ; en 2de, on complétera avec le sinus et le cercle trigonométrique.

# Exemple travaillé

**Jusqu'où monte une échelle ?** Une échelle de $5\ \text{m}$ est posée contre un mur vertical ; son pied est à $1{,}5\ \text{m}$ du mur. **a)** Quel est l'angle $\theta$ entre l'échelle et le sol ? **b)** À quelle hauteur $h$ monte-t-elle sur le mur ?

**Étape 1, reconnaître le triangle rectangle.** Le mur est vertical, le sol horizontal : le triangle (sol, mur, échelle) est rectangle. L'hypoténuse est l'échelle ($5\ \text{m}$) ; le côté adjacent à $\theta$ (angle au sol) est la distance pied-mur ($1{,}5\ \text{m}$).

**Étape 2, calculer le cosinus.**

$$\cos\theta = \frac{1{,}5}{5} = 0{,}3$$

**Étape 3, trouver l'angle.** À la calculatrice : $\theta = \arccos(0{,}3) \approx 72{,}54°$, arrondi à $72{,}5°$. (Chemin de contrôle : $\tan\theta = h/1{,}5$ et on vérifie après.)

**Étape 4, calculer la hauteur par Pythagore** (chapitre 4) :

$$h = \sqrt{5^2 - 1{,}5^2} = \sqrt{25 - 2{,}25} = \sqrt{22{,}75} \approx 4{,}77\ \text{m}$$

**Étape 5, vérifier en avant.** $1{,}5^2 + 4{,}77^2 = 2{,}25 + 22{,}75 = 25 = 5^2$ ✓ (aux arrondis près). Et $\cos(72{,}5°) \approx 0{,}30$ ✓.

```python run
import math
c = 1.5 / 5
theta = math.degrees(math.acos(c))              # chemin 1 : acos
h = math.sqrt(5**2 - 1.5**2)                    # Pythagore
h2 = 5 * math.sin(math.radians(theta))          # chemin 2 : sinus
print("cos θ =", c, "| θ =", round(theta, 2), "deg")
print("h =", round(h, 4), "m | h par sin =", round(h2, 4), "m")
print("vérif : 1,5² + h² =", 1.5**2 + h**2, "= 5² =", 25)
```

![Échelle de 5 m contre un mur, pied à 1,5 m : cos θ = 1,5/5 = 0,3, θ ≈ 72,5°, hauteur h ≈ 4,77 m](img/trigo-echelle.svg)

**Sur le graphe.** Le pied de l'échelle est à 1,5 m du mur ; l'échelle (hypoténuse, 5 m) fait un angle θ ≈ 72,5° avec le sol ; la hauteur atteinte vaut h = √(25 − 2,25) = √22,75 ≈ 4,77 m.

# Pièges classiques

> **Piège 1 — Prendre le mauvais rapport.** cos θ = adjacent/hypoténuse, **pas** opposé/hypoténuse (c'est le sinus) ni adjacent/opposé. Détection : avant d'écrire le rapport, nommer à voix haute « adjacent » (côté qui touche l'angle, sans l'hypoténuse) et « opposé » (en face).

> **Piège 2 — Oublier dans quel triangle on est.** Le cosinus exige un **triangle rectangle**. Dans un triangle quelconque, le rapport adjacent/hypoténuse n'existe pas. Détection : chercher l'angle droit d'abord.

> **Piège 3 — La calculatrice en radians.** La touche cos donne un nombre, mais arccos (cos⁻¹) renvoie l'angle dans l'unité réglée de la calculatrice : degrés (DEG) ou radians (RAD). Un résultat de 1,27 « rad » vaut 72,5°. Détection : vérifier DEG en haut de l'écran avant arccos.

> **Piège 4 — Confondre pente en % et angle.** Une pente de 8 % ne fait pas un angle de 8° : l'angle vaut arctan(0,08) ≈ 4,57°. La pente est un rapport (vertical/horizontal), l'angle se lit en degrés. Détection : % = rapport sans unité ; ° = angle.

> **Piège 5 — Diviser par cos θ = 0.** Si θ = 90°, cos θ = 0 et la formule hypoténuse = adjacent/cos θ est impossible : à 90°, le côté adjacent est nul. Détection : cos θ doit être non nul pour diviser.

# Exercices corrigés

Sept exercices, de ×1 à ×5. Chaque solution est suivie d'un bloc `::: demonstration` **100 % symbolique** testé par le bloc `python run`.

## Exercice 1 (×1) — Cosinus dans un triangle rectangle

$ABC$ est un triangle rectangle en $B$, avec $AB = 6\ \text{cm}$ et $AC = 10\ \text{cm}$. Calculer $\cos A$. Quelle est la mesure de l'angle $A$ (au degré près) ?

**Solution.** L'angle droit est en $B$, donc l'hypoténuse est $AC = 10\ \text{cm}$. Pour l'angle $A$, le côté adjacent est $AB = 6\ \text{cm}$ :

$$\cos A = \frac{AB}{AC} = \frac{6}{10} = 0{,}6$$

Angle : $A = \arccos(0{,}6) \approx 53{,}13°$, soit **53°** au degré près.

```python run
import math
c = 6 / 10
print("cos A =", c, "| A =", round(math.degrees(math.acos(c)), 2), "deg")
```

::: demonstration
**Cosinus en lettres.** Dans un triangle rectangle d'hypoténuse $h$ et de côté adjacent à l'angle $\theta$ noté $a$, on a $\cos\theta = a/h$. **Analyse d'unités** : $a$ et $h$ en m (ou cm) → rapport sans unité, entre 0 et 1.
:::

## Exercice 2 (×2) — Retrouver un angle

Dans un triangle rectangle, on mesure $\cos\theta = 0{,}8$. Donner la valeur de $\theta$ au centième de degré, puis vérifier que $\cos$ de cet angle redonne bien 0,8.

**Solution.** $\theta = \arccos(0{,}8) \approx 36{,}8699°$, soit **36,87°**. Vérification : $\cos(36{,}87°) \approx 0{,}8000$ ✓.

```python run
import math
theta = math.degrees(math.acos(0.8))
print("θ =", round(theta, 4), "deg | cos(θ) =", round(math.cos(math.radians(theta)), 6))
```

::: demonstration
**arccos en lettres.** La fonction arccos est la réciproque de cos sur $[0°\,;\,90°]$ : si $\cos\theta = c$ avec $0 \leq c \leq 1$, alors $\theta = \arccos(c)$, unique dans $[0°\,;\,90°]$ car cos y est strictement décroissante. **Unités** : $c$ sans unité, $\theta$ en degrés.
:::

## Exercice 3 (×3) — Hauteur atteinte par une échelle

Une échelle de $5\ \text{m}$ fait un angle de $60°$ avec le sol. **a)** À quelle distance du mur se trouve son pied ? **b)** À quelle hauteur monte-t-elle ?

**Solution.** Triangle rectangle, hypoténuse = échelle = $5\ \text{m}$, angle au sol $\theta = 60°$.

**a)** Le pied-mur est le côté adjacent : $d = 5 \times \cos 60° = 5 \times 0{,}5 = 2{,}5\ \text{m}$.

**b)** Hauteur par Pythagore : $h = \sqrt{5^2 - 2{,}5^2} = \sqrt{25 - 6{,}25} = \sqrt{18{,}75} \approx 4{,}33\ \text{m}$.

```python run
import math
d = 5 * math.cos(math.radians(60))
h = math.sqrt(5**2 - d**2)
h2 = 5 * math.sin(math.radians(60))   # chemin 2
print("d =", d, "m | h =", round(h, 4), "m | h par sin =", round(h2, 4), "m")
```

::: demonstration
**Côtés d'un triangle rectangle en lettres.** Hypoténuse $h$, angle $\theta$ au sommet : adjacent $= h \cos\theta$, et par Pythagore l'autre cathète vaut $\sqrt{h^2 - (h\cos\theta)^2} = h\sqrt{1 - \cos^2\theta}$. **Analyse d'unités** : m × 1 = m ✓.
:::

## Exercice 4 (×4) — Pente du toit d'un atelier (exercice pivot : bâtiment)

Le toit d'un atelier a un rampant de $6\ \text{m}$ ; sa projection horizontale mesure $5{,}2\ \text{m}$. **a)** Calculer cos θ de la pente et l'angle θ au degré près. **b)** Quelle hauteur le toit élève-t-il au-dessus du mur ?

**Solution.**

**a)** $\cos\theta = 5{,}2/6 \approx 0{,}8667$, donc $\theta = \arccos(0{,}8667) \approx 29{,}93°$, soit **30°** au degré près.

**b)** Hauteur : $h = \sqrt{6^2 - 5{,}2^2} = \sqrt{36 - 27{,}04} = \sqrt{8{,}96} \approx 2{,}99\ \text{m}$ (≈ 3 m).

```python run
import math
c = 5.2 / 6
th = math.degrees(math.acos(c))
h = math.sqrt(6**2 - 5.2**2)
print("cos θ =", round(c, 4), "| θ =", round(th, 2), "deg | h =", round(h, 4), "m")
print("vérif : 5,2² + h² =", 5.2**2 + h**2, "≈ 36")
```

::: demonstration
**Pente d'un toit en lettres.** Rampant $r$ (hypoténuse), projection horizontale $p$ (adjacent) : $\cos\theta = p/r$, et la hauteur est $\sqrt{r^2 - p^2}$ (Pythagore). **Analyse d'unités** : m/m = 1 pour cos θ ; m pour la hauteur ✓.
:::

## Exercice 5 (×3) — Les angles du triangle 3-4-5

Un triangle a pour côtés $3\ \text{cm}$, $4\ \text{cm}$, $5\ \text{cm}$. **a)** Montrer que ce triangle est rectangle. **b)** Calculer ses deux angles aigus avec le cosinus. **c)** Vérifier leur somme.

**Solution.**

**a)** Le plus grand côté mesure 5 cm. On compare les carrés : $3^2 + 4^2 = 9 + 16 = 25$ et $5^2 = 25$. D'après la réciproque du théorème de Pythagore, le triangle est rectangle, et l'angle droit est entre les côtés de 3 cm et 4 cm.

**b)** L'hypoténuse mesure 5 cm. L'angle entre les côtés de 3 cm et 5 cm a pour cosinus $3/5 = 0{,}6$ : il mesure environ 53,13°. L'angle entre les côtés de 4 cm et 5 cm a pour cosinus $4/5 = 0{,}8$ : il mesure environ 36,87°.

**c)** $53{,}13° + 36{,}87° = 90{,}00°$ : les deux angles aigus d'un triangle rectangle sont bien complémentaires ✓.

```python run
import math
a = math.degrees(math.acos(3/5))
b = math.degrees(math.acos(4/5))
print("angles aigus :", round(a, 2), "+", round(b, 2), "=", round(a + b, 2), "deg")
print("troisième angle :", 180 - round(a + b, 2), "deg")
```

::: demonstration
**Somme des angles aigus d'un triangle rectangle, en lettres.** Si un triangle a pour hypoténuse $h$ et cathètes $a$ et $b$, les deux angles aigus $\alpha$ et $\beta$ vérifient $\cos\alpha = a/h$ et $\cos\beta = b/h$. Comme $a^2 + b^2 = h^2$ (Pythagore), on a $\cos^2\alpha + \cos^2\beta = 1$, ce qui caractérise deux angles complémentaires : $\alpha + \beta = 90°$. **Unités** : rapports sans unité ; angles en degrés.
:::

## Exercice 6 (×4) — Rampe d'accès PMR (exercice pivot : accessibilité)

Une rampe d'accès PMR a une pente maximale de 5 % (critère chiffré vérifié à la recette, comme dans le [CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)) et une longueur horizontale de $12\ \text{m}$. **a)** Quel dénivelé cette rampe franchit-elle ? **b)** Quel est son angle avec l'horizontale ? **c)** cos de cet angle ?

**Solution.** Pente 5 % = 0,05 = rapport vertical/horizontal.

**a)** Dénivelé : $h = 12 \times 0{,}05 = 0{,}6\ \text{m}$.

**b)** L'angle $\theta$ vérifie $\tan\theta = 0{,}05$ (rapport opposé/adjacent), donc $\theta \approx 2{,}86°$. En 3e, on calcule plutôt le cosinus : l'hypoténuse (longueur de la rampe) vaut $\sqrt{12^2 + 0{,}6^2} = \sqrt{144{,}36} \approx 12{,}015\ \text{m}$, donc $\cos\theta = 12/12{,}015 \approx 0{,}9988$, et $\theta = \arccos(0{,}9988) \approx 2{,}86°$ ✓.

**c)** $\cos\theta \approx 0{,}9988$ (sans unité) : la rampe est presque horizontale.

![Rampe à 8 % (exemple de la section SI) : monte de 0,8 m pour 10 m parcourus ; angle ≈ 4,57° ; cos ≈ 0,997 — même calcul qu'ici avec une pente de 5 %](img/trigo-pente.svg)

```python run
import math
pente = 0.05
h = 12 * pente
rampe = math.sqrt(12**2 + h**2)
c = 12 / rampe
print("dénivelé =", h, "m | rampe =", round(rampe, 4), "m | cos θ =", round(c, 4))
print("θ =", round(math.degrees(math.acos(c)), 2), "deg (atan :",
      round(math.degrees(math.atan(pente)), 2), "deg)")
```

::: demonstration
**Pente en lettres.** Une pente de $p$ (sans unité, ex. : 0,05 = 5 %) sur une longueur horizontale $L$ donne un dénivelé $h = pL$ et une rampe (hypoténuse) $r = \sqrt{L^2 + h^2}$, d'où $\cos\theta = L/r$. **Analyse d'unités** : $L$ et $h$ en m → $r$ en m, cos θ sans unité ✓.
:::

## Exercice 7 (×5) — cos²θ + (opposé/hypoténuse)² = 1, démontré (synthèse)

**Énoncé.** Dans un triangle rectangle d'hypoténuse $h$, de côté adjacent $a$ et de côté opposé $b$ à l'angle $\theta$ : **1.** Démontrer en lettres que $\cos^2\theta + \left(\dfrac{b}{h}\right)^2 = 1$. **2.** Application : $b = 3$, $h = 5$ — calculer $\cos\theta$ sans mesurer l'angle. **3.** Ouverture : en 2de, le rapport $b/h$ s'appellera **sinus** de $\theta$, et on écrira $\cos^2\theta + \sin^2\theta = 1$ sur le cercle trigonométrique.

**Solution.**

1. Voir la démonstration ci-dessous.
2. $\cos^2\theta = 1 - (3/5)^2 = 1 - 9/25 = 16/25$, donc $\cos\theta = 4/5 = 0{,}8$ (cos θ > 0 pour un angle aigu).

```python run
import math
b, h = 3, 5
c = math.sqrt(1 - (b/h)**2)
print("cos θ =", c, "| vérif : a =", math.sqrt(h**2 - b**2), "et a/h =",
      math.sqrt(h**2 - b**2)/h)
print("cos²θ + (b/h)² =", c**2 + (b/h)**2)
```

::: demonstration
**Identité fondamentale, en lettres.** Pythagore : $a^2 + b^2 = h^2$. On divise par $h^2$ (non nul) :

$$\frac{a^2}{h^2} + \frac{b^2}{h^2} = 1 \quad\Longrightarrow\quad \left(\frac{a}{h}\right)^2 + \left(\frac{b}{h}\right)^2 = 1$$

Or $\dfrac{a}{h} = \cos\theta$, donc $\cos^2\theta + \left(\dfrac{b}{h}\right)^2 = 1$. Comme $\cos\theta \geq 0$ pour un angle aigu, $\cos\theta = \sqrt{1 - \left(\dfrac{b}{h}\right)^2}$. **Analyse d'unités** : $a$, $b$, $h$ en m → rapports sans unité ✓.
:::

# Ce qu'il faut retenir

- Triangle rectangle : **hypoténuse** (en face de l'angle droit), **adjacent** (touche l'angle), **opposé** (en face).
- $\cos\theta = \dfrac{\text{adjacent}}{\text{hypoténuse}}$, nombre **sans unité** entre 0 et 1 ; cos 0° = 1, cos 60° = 0,5, cos 90° = 0 (décroissant).
- adjacent = hypoténuse × cos θ ; hypoténuse = adjacent ÷ cos θ (si cos θ ≠ 0).
- θ = arccos(cos θ) à la calculatrice (**en degrés**, vérifier DEG).
- Pythagore : $\cos^2\theta + (opposé/hypoténuse)^2 = 1$. Pente % = rapport sans unité, pas un angle.
- Atelier GMP : échelles, rampes, toits, queues d'aronde se calculent avec cos θ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Où |
|---|---|---|
| cos d'un angle aigu | cos θ = adjacent/hypoténuse | Ex. 1 |
| Angle depuis cos | θ = arccos(c) en degrés | Ex. 2, 4 |
| Côté adjacent | adjacent = hypoténuse × cos θ | Ex. 3 |
| Hauteur (Pythagore) | h = √(hyp² − adj²) | Exemple ; ex. 3, 4 |
| Vérifier un angle droit | cos des 2 angles aigus → somme 90° | Ex. 5 |
| Pente % → angle | cos θ = L/√(L² + (pL)²) | Ex. 6 (pivot) |
| Identité | cos²θ + (opp/hyp)² = 1 | Ex. 7 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de mathématiques)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Mathovore — cosinus en 3e (triangle rectangle)](https://mathovore.fr/la-trigonometrie-dans-le-triangle-rectangle-cours-maths-32)
- [Vidéo — Yvan Monka : cosinus, triangle rectangle (3e)](https://www.youtube.com/results?search_query=yvan+monka+cosinus+triangle+rectangle+3%C3%A8me)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
- Chapitre précédent : [Thalès](10-theoreme-de-thales.md) · suivant : [géométrie dans l'espace](12-geometrie-dans-l-espace.md)
