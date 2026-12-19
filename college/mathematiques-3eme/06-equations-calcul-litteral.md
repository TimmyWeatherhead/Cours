---
id: Timmy-MAT-3EM-ECAL-001
titre: Équations et calcul littéral : remonter une formule
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, équations, calcul littéral, inverser une formule, vitesse de coupe]
ordre: 6
resume: Une formule se lit dans les deux sens : dans l'un elle calcule, dans l'autre on la résout en défaisant les opérations dans l'ordre inverse. À l'atelier, c'est trouver la fréquence de broche ou le diamètre à partir d'une vitesse de coupe imposée.
---

> **Fil rouge 5 (logique & algorithmique)** · **Point de départ du fil** · **Vient de** : [proportionnalité et fonctions](01-proportionnalite-pourcentages-fonctions-lineaires.md) (fil 1) · **Sert à** : [boucles et organigrammes](14-algorithmique-programmation.md) → dichotomie → moindres carrés (2de), réglage des machines

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · calcul littéral, équations du premier degré, formules littérales

# Ce que la notion représente

## Une formule est une machine à calculer

À l'atelier, la vitesse de coupe se calcule avec

$$V_c = \frac{\pi \times D \times N}{1000}$$

($V_c$ en m/min, $D$ le diamètre en mm, $N$ la fréquence de rotation en tr/min). On peut voir cette formule comme une **chaîne de machines** : on entre $D$, on multiplie par $\pi$, puis par $N$, puis on divise par 1000, et le résultat sort. Dans ce sens, il suffit de faire les opérations dans l'ordre.

Mais souvent, la question est posée **à l'envers**. Le fabricant d'outils impose la vitesse de coupe ; la machine tourne à une fréquence donnée ; on cherche le diamètre. On connaît la sortie, on cherche l'entrée.

::: facile
Une formule est comme une **machine**.
On entre des nombres.
La machine fait des calculs dans l'ordre.
Elle donne un résultat.
Parfois, on connaît le résultat et on cherche un nombre du départ.
:::

## Résoudre, c'est faire marcher la machine à l'envers

Pour remonter la chaîne, on **défait** chaque opération par l'opération contraire : une multiplication se défait par une division, une addition par une soustraction. Et on les défait **dans l'ordre inverse** : la dernière opération faite est la première défaite, comme on enlève d'abord ses chaussures avant ses chaussettes.

![1. Le calcul en avant : D = 47,7 mm, × π, × 1200, ÷ 1000, donne Vc ≈ 180 m/min. 2. Le calcul à l'envers : Vc = 180, × 1000, ÷ 1200, ÷ π, redonne D ≈ 47,7 mm](img/equations-machine.svg)

::: facile
On fait marcher la machine à l'envers.
Une multiplication se défait par une division.
Une addition se défait par une soustraction.
On défait les calculs du dernier au premier.
:::

## Une équation est une balance

Une **équation** est une égalité dans laquelle figure un nombre inconnu, désigné par une lettre, l'**inconnue**. **Résoudre** l'équation, c'est trouver toutes les valeurs de l'inconnue pour lesquelles l'égalité est vraie : ce sont les **solutions**.

Une égalité est une balance en équilibre. On peut faire n'importe quelle opération, à condition de la faire **sur les deux plateaux** : l'équilibre est conservé. Par exemple :

$$2x + 5 = 13 \iff 2x = 13 - 5 = 8 \iff x = \frac{8}{2} = 4$$

![La balance 2x + 5 = 13 : 1. deux boîtes x et 5 unités à gauche, 13 unités à droite. 2. On retire 5 unités de chaque côté : 2x = 8. 3. On partage chaque côté en deux : x = 4](img/equations-balance.svg)

```mermaid
flowchart TB
    F["Formule<br/>Vc = π D N / 1000"] --> A["En avant<br/>je calcule Vc"]
    F --> R["À l'envers<br/>je cherche D ou N"]
    R --> O["Défaire<br/>ordre inverse"]
    R --> B["Balance<br/>deux côtés"]
    O --> V["Vérifier<br/>en avant"]
    B --> V
```

> **À retenir** : résoudre, ce n'est pas une recette magique, c'est **rembobiner le calcul**. Ce geste, « je connais le résultat, je cherche l'entrée », est le point de départ de tout le fil : quand on ne pourra plus rembobiner à la main, un algorithme le fera par essais — c'est exactement le programme de l'automate M221, voir [programmation et robotique](../technologie-3eme/09-programmation-robotique.md).

::: facile
Une **équation** contient un nombre inconnu, écrit avec une lettre.
Une équation est comme une **balance** en équilibre.
On fait la même opération des 2 côtés.
La balance reste en équilibre.
On trouve la valeur de l'inconnue : on **résout** l'équation.
:::

# Les formules

## L'équation du premier degré

Une équation de la forme $ax + b = c$, où $a$, $b$, $c$ sont des nombres connus et $a \neq 0$, est une **équation du premier degré** d'inconnue $x$. On défait d'abord l'addition, puis la multiplication :

$$ax + b = c$$

$$ax = c - b$$

$$x = \frac{c - b}{a}$$

Par exemple, pour $2x + 5 = 13$ : $2x = 13 - 5 = 8$, puis

$$x = \frac{8}{2} = 4$$

**Ce que cela représente.**

- **Données.** La droite $y = ax + b$, représentation graphique de la fonction affine $x \mapsto ax + b$, et la droite horizontale $y = c$.
- **Méthode.** On part de la hauteur $c$, on rejoint la droite, on descend sur l'axe des abscisses : on cherche l'**antécédent** $x$ de $c$, tel que $ax + b = c$.
- **Résultat.** Pour $y = 2x + 5$ et $y = 13$ : $2x + 5 = 13 \iff x = 4$, point d'intersection $(4 \,;\, 13)$.
- **Interprétation.** Résoudre $ax + b = c$, c'est lire la droite **à l'envers** : la solution est l'**abscisse du point où elles se croisent**.

![La droite y = 2x + 5 et la ligne y = 13 se croisent au point (4 ; 13) : la solution de 2x + 5 = 13 est x = 4](img/equations-droite.svg)

## Inverser une formule à plusieurs lettres

Une formule d'atelier relie plusieurs grandeurs. On peut l'inverser pour **n'importe laquelle** d'entre elles, avec la même méthode. Partant de $V_c = \frac{\pi D N}{1000}$, on multiplie les deux côtés par 1000, puis on divise par ce qui accompagne la lettre cherchée :

$$N = \frac{1000 \times V_c}{\pi \times D}$$

$$D = \frac{1000 \times V_c}{\pi \times N}$$

**Ce que cela représente.**

- **Données.** Une vitesse de coupe imposée, $V_c = 180$ m/min ; deux outils, $D = 20$ mm et $D = 50$ mm.
- **Méthode.** La formule de $N$ donne $D \times N = 1000\,V_c / \pi$, constant : $N$ et $D$ sont **inversement proportionnels**.
- **Résultat.** On obtient (dessin) :

  $$N = \frac{180\,000}{\pi \times 20} \approx 2865 \text{ tr/min} \qquad N = \frac{180\,000}{\pi \times 50} \approx 1146 \text{ tr/min}$$

- **Interprétation.** **Plus le diamètre est grand, plus il faut tourner lentement.** La courbe est une **hyperbole** (étudiée en Seconde avec la fonction inverse).

![La courbe N = 180 000 / (π D) pour D de 10 à 100 mm, à Vc = 180 m/min : 2865 tr/min pour D = 20 mm, 1146 tr/min pour D = 50 mm](img/equations-hyperbole.svg)

| Je connais | Je cherche | Je fais |
|---|---|---|
| $D$ et $N$ | $V_c$ | calcul direct, $V_c = \frac{\pi D N}{1000}$ |
| $V_c$ et $D$ | $N$ | $N = \frac{1000\,V_c}{\pi D}$ |
| $V_c$ et $N$ | $D$ | $D = \frac{1000\,V_c}{\pi N}$ |

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x$ | l'inconnue, la valeur cherchée | le diamètre à dresser |
| $a$, $b$, $c$ | les nombres connus | coefficients d'une formule |
| $V_c$ | vitesse de coupe (m/min) | 180 m/min pour un acier |
| $N$ | fréquence de rotation (tr/min) | 1200 tr/min au mandrin |
| $D$ | diamètre (mm) | diamètre de la pièce ou de la fraise |

## Le regard du Système international

Les formules de l'atelier se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base — mètre (m), kilogramme (kg), seconde (s), ampère (A), kelvin (K), mole (mol), candela (cd) — et les unités dérivées, comme le newton $1\text{N} = 1\text{kg·m·s}^{-2}$.

**La vitesse de coupe, pas à pas.** La formule $V_c = \frac{\pi D N}{1000}$ mélange deux unités usuelles : $D$ en mm et $N$ en tr/min. Convertissons **avant** de calculer : $1\text{mm} = 10^{-3}\text{m}$ et $1\text{tr/min} = \frac{1}{60}\text{s}^{-1}$. En unités SI strictes :

$$V_c\text{(m/s)} = \pi \times D_{SI} \times N_{SI} = \pi \times (D \times 10^{-3}) \times \frac{N}{60}$$

et comme $1\text{min} = 60\text{s}$, passer en m/min multiplie par 60 :

$$V_c\text{(m/min)} = 60 \times \pi \times D \times 10^{-3} \times \frac{N}{60} = \frac{\pi D N}{1000} \;\text{✓}$$

Le facteur 1000 de la formule d'atelier n'est donc pas magique : c'est $10^{3}$ (le mm) × 60 (le min) ÷ 60 — il traduit le passage mm → m et tr/min → m/min. **C'est pourquoi il faut convertir avant de calculer, jamais après.**

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $V_c = \dfrac{\pi D N}{1000}$ | $D$ en mm, $N$ en tr/min, $V_c$ en m/min | $(10^{-3}\text{m}) \times (1/60\text{s}^{-1}) \times 60 = 10^{-3}\text{m/s}$ → m/min ✓ |
| $F = m \times a$ | $m$ en kg, $a$ en m/s², $F$ en N | $\text{kg} \times \text{m·s}^{-2} = \text{N}$ ✓ |
| $F = k \times x$ | $k$ en N/m, $x$ en m, $F$ en N | $(\text{N/m}) \times \text{m} = \text{N}$ ✓ (en atelier $k$ en N/mm et $x$ en mm : même rapport) |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $3\text{m} + 2\text{s}$ n'a pas de sens. Si une donnée arrive dans une autre unité (mm, tr/min, kWh…), on la convertit dans l'unité de la formule **avant** tout calcul — c'est le piège n°5.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>(fil 1)"] --> N["Remonter<br/>une formule"]
    N --> B["Boucles :<br/>essayer des valeurs"]
    B --> D["Dichotomie :<br/>encadrer"]
    D --> M["Moindres carrés :<br/>ajuster"]
```

Le fil 1 a donné la [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md), la formule la plus simple ($y = kx$, qu'on inverse en $x = \frac{y}{k}$). Ce cours généralise le geste à toutes les formules qu'on sait défaire opération par opération.

Mais certaines équations ne se défont pas à la main. La suite du fil répond au même besoin, « je connais la sortie, je cherche l'entrée », avec des moyens de plus en plus puissants :

- **[Boucles](14-algorithmique-programmation.md).** Elles essaient des valeurs une à une.
- **Dichotomie** (2de). Elle encadre la solution en coupant l'intervalle en deux.
- **Moindres carrés** (2de). Ils trouvent les paramètres d'un modèle à partir de mesures.

# Exemple travaillé

**Quel diamètre dresser ?** Un acier se tourne à $V_c = 180$ m/min. Le mandrin est réglé à $N = 1200$ tr/min. À quel diamètre la vitesse de coupe est-elle exactement celle demandée ?

**Étape 1, écrire l'équation.** On remplace ce qu'on connaît :

$$180 = \frac{\pi \times D \times 1200}{1000}$$

**Étape 2, défaire la division par 1000.** On multiplie les deux côtés par 1000 :

$$180\,000 = \pi \times 1200 \times D \approx 3770 \times D$$

**Étape 3, défaire la multiplication.** On divise les deux côtés par $\pi \times 1200$ :

$$D = \frac{180\,000}{\pi \times 1200} \approx 47{,}7 \text{ mm}$$

**Étape 4, vérifier en avant.** On recalcule la vitesse de coupe avec $D = 47{,}7$ :

$$V_c = \frac{\pi \times 47{,}7 \times 1200}{1000} \approx 179{,}8 \text{ m/min} \;✓$$

L'écart de 0,2 m/min vient de l'arrondi de $D$ au dixième.

```python run
import math
Vc, N = 180, 1200
D = 1000 * Vc / (math.pi * N)
print(f"D = {D:.2f} mm")
print(f"vérification : Vc = {math.pi * D * N / 1000:.1f} m/min")
```

![La droite Vc = π × D × 1200 / 1000 ≈ 3,77 D pour D de 0 à 80 mm, et la ligne Vc = 180 m/min : elles se croisent en D ≈ 47,7 mm](img/equations-graphe-ex.svg)

**Sur le graphe.**

- **Droite.** À $N = 1200$ tr/min fixé, $V_c$ est **proportionnelle** à $D$ : une droite qui passe par l'origine, de coefficient directeur :

  $$\frac{\pi \times 1200}{1000} \approx 3{,}77$$

- **Lecture.** On part de $V_c = 180$ sur l'axe vertical, on rejoint la droite, on descend : $D = 180 / 3{,}77 \approx 47{,}7$ mm.
- **Interprétation.** C'est exactement le calcul de l'étape 3, lu sur le dessin.

**Étape 5, interpréter.** En tournage, le diamètre diminue à chaque passe. Si la fréquence reste à 1200 tr/min, la vitesse de coupe baisse avec lui. Sur une pièce de 30 mm, elle ne vaudrait plus que $3{,}77 \times 30 \approx 113$ m/min.

# Pièges classiques

> **Piège 1** : défaire dans le mauvais ordre. Dans $2x + 5 = 13$, diviser d'abord par 2 donne $x + 2{,}5 = 6{,}5$, donc $x = 4$ : ça marche, mais à condition de diviser **aussi** le 5. Celui qui écrit $x + 5 = 6{,}5$ trouve $x = 1{,}5$, faux. Défaire d'abord l'addition, puis la multiplication, évite le piège **Détection :** défaire d'abord l'addition/soustraction, puis la multiplication/division.

> **Piège 2** : ne faire l'opération que d'un côté. Passer de $3x - 7 = 14$ à $3x = 14$ en « effaçant » le $-7$ casse la balance et donne $x \approx 4{,}67$ (valeur approchée de $14/3$) au lieu de 7. Toute opération se fait sur les deux côtés : ici, ajouter 7 des deux côtés **Détection :** toute opération se fait sur les deux membres de l'égalité ; un membre modifié sans l'autre casse la balance.

> **Piège 3 — Diviser par une lettre qui peut être nulle.** Dans $ax = b$, on divise par $a$ : c'est licite seulement si $a \neq 0$. Si $a = 0$, l'équation devient $0 = b$ : ou bien elle est impossible ($b \neq 0$), ou bien tout nombre convient ($b = 0$). Ne jamais diviser sans cette précaution. Détection : regarder le coefficient de $x$ avant de diviser.

> **Piège 4 — Oublier de vérifier en avant.** Une solution trouvée est une hypothèse, pas une preuve : on la reporte dans l'équation de départ. $x = 4$ pour $2x + 5 = 13$ se vérifie en calculant $2 \times 4 + 5 = 13$. Sans cette vérification, une faute de signe reste invisible. Détection : une ligne « Vérification : … ✓ » obligatoire sous chaque solution.

> **Piège 5** : se tromper d'unités en remontant. $V_c$ est en m/min et $D$ en mm : c'est le facteur 1000 qui fait le pont. Si on l'oublie, on trouve $D \approx 0{,}048$, un diamètre en mètres pris pour des millimètres. Le contrôle : recalculer en avant, comme à l'étape 4 **Détection :** recalculer en avant avec les unités ; un résultat dont l'unité ne colle pas dénonce le facteur 1000 oublié.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Trois équations (×1)

Résoudre :

1. $3x - 7 = 14$
2. $\frac{x}{4} + 2 = 9$
3. $5(x + 3) = 40$

**Solution**

1. **Défaire la soustraction, puis la multiplication.**

   $$3x = 14 + 7 = 21 \qquad x = \frac{21}{3} = 7$$

   Vérification : $3 \times 7 - 7 = 14$ ✓.

2. **Défaire l'addition, puis la division.**

   $$\frac{x}{4} = 9 - 2 = 7 \qquad x = 7 \times 4 = 28$$

   Vérification :

   $$\frac{28}{4} + 2 = 9 \;✓$$

3. **Défaire la multiplication par 5 en premier**, puisque c'est la dernière opération faite (la parenthèse est calculée avant) :

   $$x + 3 = \frac{40}{5} = 8 \qquad x = 8 - 3 = 5$$

   Vérification : $5 \times (5 + 3) = 40$ ✓.

::: demonstration

**Données.** Les trois équations de l'énoncé.

**On cherche.** La solution de chaque équation.

**Raisonnement.** Démonstration directe : on applique la même opération aux deux membres jusqu'à isoler $x$.

**Étape 1, première équation.** On part de l'équation de l'énoncé :

$$3x - 7 = 14$$

On ajoute 7 aux deux membres :

$$3x = 14 + 7 = 21$$

On divise les deux membres par 3 :

$$x = \frac{21}{3} = 7$$

**Étape 2, deuxième équation.** On part de l'équation de l'énoncé :

$$\frac{x}{4} + 2 = 9$$

On soustrait 2 aux deux membres :

$$\frac{x}{4} = 9 - 2 = 7$$

On multiplie les deux membres par 4 :

$$x = 4 \times 7 = 28$$

**Étape 3, troisième équation.** On part de l'équation de l'énoncé :

$$5(x + 3) = 40$$

On divise les deux membres par 5 :

$$x + 3 = \frac{40}{5} = 8$$

On soustrait 3 aux deux membres :

$$x = 8 - 3 = 5$$

**Conclusion.** Les solutions sont respectivement 7, 28 et 5.

:::

```python run
for nom, f, x in (("3x − 7", lambda x: 3 * x - 7, 7), ("x/4 + 2", lambda x: x / 4 + 2, 28), ("5(x + 3)", lambda x: 5 * (x + 3), 5)):
    print(f"x = {x} : {nom} = {f(x)}")
```

![Trois graphes : 1. la droite y = 3x − 7 coupe y = 14 en x = 7. 2. la droite y = x/4 + 2 coupe y = 9 en x = 28. 3. la droite y = 5(x + 3) coupe y = 40 en x = 5](img/equations-graphe-ex1.svg)

**Sur le graphe.**

- **Lecture.** Chaque équation est une droite coupée par une ligne horizontale ; on lit les solutions $x = 7$, $x = 28$ et $x = 5$ sur l'axe horizontal.
- **Panneau 2.** La droite monte lentement (coefficient directeur $1/4$) : il faut aller jusqu'à $x = 28$ pour atteindre $y = 9$.
- **Panneau 3.** La droite monte vite (coefficient directeur 5) : la solution arrive tôt.
- **Interprétation.** Plus le coefficient directeur est petit, plus la solution est loin.

## Exercice 2 — Remonter une chaîne de formules (×2)

Un ressort suit la loi $F = k \times x$, avec une raideur $k = 25$ N/mm (loi de Hooke mesurée à l'essai de traction : [matériaux et essais](../technologie-3eme/05-materiaux-essais.md)). On mesure une force de valeur $F = 180$ N. Dans le mécanisme, l'allongement $x$ du ressort vaut le quart du débattement $d$ de la pédale : $x = \frac{d}{4}$.

1. Calculer l'allongement $x$.
2. En déduire le débattement $d$.

**Solution**

1. **Inverser la loi du ressort.** On divise les deux côtés par $k$ :

   $$x = \frac{F}{k} = \frac{180}{25} = 7{,}2 \text{ mm}$$

2. **Inverser la seconde formule.** On multiplie les deux côtés par 4 :

   $$d = 4 \times x = 4 \times 7{,}2 = 28{,}8 \text{ mm}$$

   Vérification en avant :

   $$x = \frac{28{,}8}{4} = 7{,}2\text{ mm}$$

   puis $F = 25 \times 7{,}2 = 180$ N ✓.

::: demonstration

**Données.** $F = k \times x$ avec $k = 25$ N/mm et $F = 180$ N ; $x = \frac{d}{4}$.

**On cherche.** L'allongement $x$, puis le débattement $d$.

**Raisonnement.** Démonstration directe : on isole $x$ dans la loi du ressort, puis $d$ dans la relation du levier.

**Étape 1, l'allongement.** On divise les deux membres de $F = k \times x$ par $k$, qui n'est pas nul :

$$x = \frac{F}{k}$$

Application numérique, avec $F = 180$ N et $k = 25$ N/mm :

$$x = \frac{180}{25} = 7{,}2 \text{ mm}$$

**Étape 2, le débattement.** On multiplie les deux membres de $x = \frac{d}{4}$ par 4 :

$$d = 4 \times x$$

On remplace $x$ par la valeur trouvée à l'étape 1 :

$$d = 4 \times 7{,}2 = 28{,}8 \text{ mm}$$

**Conclusion.** L'allongement vaut 7,2 mm et le débattement de la pédale 28,8 mm.

:::

```python run
k, F = 25, 180
x = F / k
d = 4 * x
print(f"x = {x} mm ; d = {d:.1f} mm ; contrôle : F = {k * d / 4} N")
```

![1. La droite F = 25 x : la force de 180 N correspond à x = 7,2 mm. 2. La droite x = d / 4 : l'allongement 7,2 mm correspond à d = 28,8 mm](img/equations-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** De $F = 180$ N sur l'axe vertical à $x = 180 / 25 = 7{,}2$ mm sur l'axe horizontal.
- **Panneau 2.** Ces 7,2 mm deviennent la hauteur de départ : $d = 4 \times 7{,}2 = 28{,}8$ mm.
- **Interprétation.** Une chaîne de formules se remonte **étage par étage**, en commençant par le dernier.

## Exercice 3 — Fréquence de broche d'une fraise réaffûtée (×4, exercice pivot : usinage)

**Énoncé.** On fraise de l'aluminium avec une fraise de diamètre 12 mm. Le fabricant impose $V_c = 250$ m/min. La broche de la machine ne dépasse pas 8000 tr/min. La puissance de coupe $P = F_c \times V_c$ et le rendement se calculent au chapitre [énergie, conversions et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md).

![1. La fraise neuve de 12 mm et la même fraise réaffûtée à 11 mm, avec la vitesse de coupe à la périphérie. 2. Le calcul à l'envers : Vc = 250 m/min, × 1000, ÷ π, ÷ D, donne N](img/equations-fraise.svg)

1. Calculer la fréquence de rotation $N$ pour $D = 12$ mm.
2. Réaffûtée, la fraise ne mesure plus que 11 mm. Recalculer $N$. Que remarque-t-on ?
3. Jusqu'à quel diamètre peut-on réaffûter la fraise en gardant $V_c = 250$ m/min sur cette machine ?

**Solution**

1. **Fraise neuve.**

   $$N = \frac{1000 \times 250}{\pi \times 12} \approx 6631 \text{ tr/min}$$

2. **Fraise réaffûtée.**

   $$N = \frac{250\,000}{\pi \times 11} \approx 7234 \text{ tr/min}$$

   Le diamètre a baissé d'environ 8 %, et la fréquence a dû **monter** d'environ 9 % :

   $$\frac{11}{12} \approx 0{,}917 \qquad \frac{7234}{6631} \approx 1{,}091$$

   À vitesse de coupe imposée, $N$ et $D$ varient **en sens inverse** : leur produit reste constant.

3. **Diamètre minimal.** On inverse la formule pour $D$, avec la fréquence maximale :

   Application numérique, avec $1000 \times V_c = 250\,000$ :

   $$D = \frac{250\,000}{\pi \times 8000} \approx 9{,}95 \text{ mm}$$

   En dessous d'environ 10 mm, la broche ne tourne plus assez vite pour tenir 250 m/min. **Décision** : on peut réaffûter la fraise jusqu'à 10 mm ; plus petite, elle travaillera en dessous de la vitesse conseillée (moins bon état de surface en aluminium), ou elle ira sur une machine plus rapide.

::: demonstration

**Données.** $V_c = 250$ m/min ; $D = 12$ mm, puis $D = 11$ mm ; $N_{\max} = 8000$ tr/min.

**On cherche.** La fréquence $N$ pour chaque diamètre, puis le diamètre minimal.

**Raisonnement.** Démonstration directe : on isole $N$ dans la formule de la vitesse de coupe, puis $D$.

**Étape 1, isoler $N$.** On multiplie les deux membres de $V_c = \frac{\pi D N}{1000}$ par 1000, puis on les divise par $\pi D$ :

$$N = \frac{1000 \times V_c}{\pi \times D}$$

**Étape 2, fraise neuve.**

$$N = \frac{250\,000}{\pi \times 12} \approx 6631 \text{ tr/min}$$

**Étape 3, fraise réaffûtée.**

$$N = \frac{250\,000}{\pi \times 11} \approx 7234 \text{ tr/min}$$

**Étape 4, diamètre minimal.** On isole $D$ de la même façon et on prend $N = 8000$ :

$$D = \frac{1000 \times V_c}{\pi \times N}$$

Application numérique, avec $1000 \times V_c = 250\,000$ :

$$D = \frac{250\,000}{\pi \times 8000} \approx 9{,}95 \text{ mm}$$

**Conclusion.** Il faut 6631 tr/min avec la fraise neuve et 7234 tr/min avec la fraise de 11 mm ; on peut la réaffûter jusqu'à environ 10 mm.

:::

```python run
from math import pi

Vc, N_max = 250, 8000
for D in (12, 11):
    print(f"D = {D} mm : N = {1000 * Vc / (pi * D):.0f} tr/min")
print(f"diamètre minimal : {1000 * Vc / (pi * N_max):.2f} mm")
```

![La courbe N = 250 000 / (π D) pour D de 6 à 20 mm : 6631 tr/min à 12 mm, 7234 tr/min à 11 mm ; la limite de broche 8000 tr/min coupe la courbe en D ≈ 9,95 mm](img/equations-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe.** L'hyperbole $N = 250\,000 / (\pi D)$, qui passe par les deux points calculés : 6631 tr/min à 12 mm, 7234 tr/min à 11 mm.
- **Ligne violette.** La limite de la broche, 8000 tr/min ; elle coupe la courbe en $D = 250\,000 / (8000\,\pi) \approx 9{,}95$ mm.
- **Interprétation.** À gauche de ce point, la courbe passe au-dessus de la limite : la machine ne suit plus.

**Remonter une formule ne sert pas qu'à trouver une valeur : en y mettant les limites de la machine, on trouve les limites du réglage.**

## Exercice 4 — L'inconnue des deux côtés (×2)

**Énoncé.** Résoudre :

1. $7x - 3 = 2x + 12$
2. $\frac{3(x-2)}{4} = \frac{x+1}{2}$

**Solution.**

1. On regroupe les $x$ à gauche et les nombres à droite : on ajoute $3$ des deux côtés et on soustrait $2x$ des deux côtés :

   $$7x - 2x = 12 + 3 \qquad 5x = 15 \qquad x = \frac{15}{5} = 3$$

   Vérification : $7 \times 3 - 3 = 18$ et $2 \times 3 + 12 = 18$ ✓.

2. On multiplie les deux membres par 4 (le plus grand dénominateur) :

   $$3(x - 2) = 2(x + 1)$$

   On développe : $3x - 6 = 2x + 2$. On regroupe : $3x - 2x = 2 + 6$, donc $x = 8$.

   Vérification : $\frac{3 \times (8-2)}{4} = \frac{18}{4} = 4{,}5$ et $\frac{8+1}{2} = 4{,}5$ ✓.

::: demonstration

**Regrouper les inconnues.** Soit l'équation $ax + b = cx + d$, avec $a$, $b$, $c$, $d$ connus et $a 
eq c$. On soustrait $cx$ des deux membres, puis $b$ :

$$ax - cx = d - b$$

On factorise le membre de gauche (distributivité, chapitre 5) :

$$(a - c)\,x = d - b$$

Comme $a - c 
eq 0$, on divise les deux membres par $a - c$ :

$$x = \frac{d - b}{a - c}$$

**Conclusion.** L'équation $ax + b = cx + d$ admet une **unique** solution, $x = \dfrac{d-b}{a-c}$, dès que $a 
eq c$. **Analyse d'unités** : si les deux membres portent l'unité $U$ et $x$ l'unité $U_x$, alors $a$ et $c$ portent $U/U_x$, et $b$, $d$ portent $U$ ; le quotient $\dfrac{d-b}{a-c}$ redonne bien l'unité $U_x$ de l'inconnue.

:::

```python run
def solution(a, b, c, d):
    return (d - b) / (a - c)
print("littéral a=7,b=-3,c=2,d=12 : x =", solution(7, -3, 2, 12))
print("vérif 1 : 7*3-3 =", 7*3-3, "= 2*3+12 =", 2*3+12)
x = solution(3, -6, 2, 2)
print("équation 2 : x =", x, "; 3*(x-2)/4 =", 3*(x-2)/4, "= (x+1)/2 =", (x+1)/2)
```

## Exercice 5 — Forfait de sous-traitance (×3)

**Énoncé.** Un sous-traitant facture $P = 2{,}5\,x + 40$ (en €) : un forfait de réglage de 40 € plus 2,5 € par pièce usinée $x$. Le budget du poste est de 115 €. Combien de pièces peut-on usiner au maximum ?

**Solution.** On résout $2{,}5x + 40 = 115$. On soustrait 40 des deux côtés : $2{,}5x = 75$. On divise par 2,5 (diviser par 25 puis multiplier par 10) :

$$x = \frac{75}{2{,}5} = \frac{750}{25} = 30$$

Vérification : $2{,}5 \times 30 + 40 = 75 + 40 = 115$ € ✓. On peut usiner **30 pièces** exactement ; 31 coûteraient $2{,}5 \times 31 + 40 = 117{,}50$ €, hors budget.

::: demonstration

**Inverser une formule affine.** Soit $P = a\,x + b$ avec $a 
eq 0$. On soustrait $b$ des deux membres : $P - b = a\,x$. On divise les deux membres par $a$ :

$$x = \frac{P - b}{a}$$

**Interprétation.** C'est la lecture à l'envers de la droite $y = ax + b$ (chapitre 7) : $x$ est l'**antécédent** de $P$. **Analyse d'unités** : $a$ porte « € par pièce », $b$ et $P$ portent des € ; le quotient $\dfrac{P-b}{a}$ redonne bien des pièces.

:::

```python run
P, a, b = 115, 2.5, 40
x = (P - b) / a
print("x = (115 - 40) / 2,5 =", x, "pièces")
print("contrôle : 2,5 * 30 + 40 =", 2.5 * 30 + 40, "€")
print("31 pièces coûteraient", 2.5 * 31 + 40, "€ (hors budget)")
```

## Exercice 6 — Réglage d'une presse (×4, exercice pivot : mécanique)

**Énoncé.** Une presse suit la loi $F = k\,x$ avec $k = 40$ N/mm. Le débattement de la pédale vaut $\lambda$ fois l'enfoncement : $d = \lambda\,x$ avec $\lambda = 3$. La course maximale est $d_{\max} = 12$ mm. La pièce à emboutir exige $x = 6{,}5$ mm. La presse convient-elle ?

**Solution.**

1. Enfoncement maximal permis : on inverse $d = 3x$, donc

   $$x_{\max} = \frac{d_{\max}}{3} = \frac{12}{3} = 4\ \text{mm}$$

2. La pièce exige $x = 6{,}5$ mm, et $6{,}5 > 4$ : **la presse ne convient pas**.
3. Si on forçait $x = 6{,}5$ mm : la course atteindrait $d = 3 \times 6{,}5 = 19{,}5$ mm (au-delà de la butée 12 mm), et la force serait $F = 40 \times 6{,}5 = 260$ N.

**Décision d'atelier.** Soit on change de presse (course $\geq 19{,}5$ mm), soit on révise la gamme pour viser $x \leq 4$ mm — la force maximale utile vaut alors $F_{\max} = 40 \times 4 = 160$ N.

::: demonstration

**Passer une contrainte dans une formule.** Soit $F = k\,x$ et $d = \lambda\,x$ avec $k > 0$, $\lambda > 0$, et la contrainte $d \leq d_{\max}$. Comme $x = \dfrac{d}{\lambda}$, la contrainte devient :

$$x \leq \frac{d_{\max}}{\lambda} = x_{\max}$$

et la force maximale réalisable vaut :

$$F_{\max} = k\,x_{\max} = \frac{k\,d_{\max}}{\lambda}$$

**Conclusion.** Toute exigence $x_{\text{exigé}} > x_{\max}$ est **irréalisable** sur cette machine : la formule et sa contrainte se lisent ensemble. **Analyse d'unités** : $k$ en N/mm, $x$ et $d_{\max}$ en mm, $\lambda$ sans unité, $F$ en N — l'homogénéité est respectée.

:::

```python run
k, lam, d_max = 40, 3, 12
x_max = d_max / lam
print("x max = 12 / 3 =", x_max, "mm ; F max = 40 * 4 =", k * x_max, "N")
x = 6.5
print("exigé 6,5 mm : d = 3 * 6,5 =", lam * x, "mm > 12 mm -> presse insuffisante ; F =", k * x, "N")
```

## Exercice 7 — Résoudre en lettres, puis discuter (×5, synthèse)

**Énoncé.** Soit l'équation $ax + b = cx + d$, où $a$, $b$, $c$, $d$ sont des nombres connus.

1. Dans le cas $a \neq c$, exprimer $x$ en fonction de $a$, $b$, $c$, $d$.
2. Application : résoudre $5x + 3 = 2x + 12$.
3. Discuter les cas $a = c$ : que se passe-t-il ?

**Solution.**

1. Voir la démonstration ci-dessous : $x = \dfrac{d - b}{a - c}$.
2. Avec $a = 5$, $b = 3$, $c = 2$, $d = 12$ :

   $$x = \frac{12 - 3}{5 - 2} = \frac{9}{3} = 3$$

   Vérification : $5 \times 3 + 3 = 18$ et $2 \times 3 + 12 = 18$ ✓.

3. Si $a = c$, le terme en $x$ s'annule : l'équation devient $b = d$. Si $b \neq d$, elle est **impossible** (aucune solution) ; si $b = d$, **tout** nombre $x$ convient (une infinité de solutions). Ce sont les équations « pièges » que les algorithmes du [chapitre 14](14-algorithmique-programmation.md) sauront détecter en testant des valeurs.

::: demonstration

**Théorème de l'équation du premier degré.** Soient $a$, $b$, $c$, $d$ des nombres, avec $a \neq c$. On part de :

$$ax + b = cx + d$$

On soustrait $cx$ des deux membres, puis $b$ :

$$ax - cx = d - b$$

On factorise à gauche (distributivité) :

$$(a - c)\,x = d - b$$

Comme $a - c \neq 0$, on divise les deux membres par $a - c$ :

$$x = \frac{d - b}{a - c}$$

Chaque étape est une équivalence ($\iff$) : cette valeur est donc l'**unique** solution. **Interprétation** : quand $a$ et $c$ sont très proches, $a - c$ est très petit, et la solution $x$ devient très grande — le cas « presque indéterminé », qui rend les mesures sensibles (incertitudes, en physique). **Analyse d'unités** : si les deux membres portent l'unité $U$ et $x$ l'unité $U_x$, alors $a$, $c$ portent $U/U_x$ et $b$, $d$ portent $U$ ; le quotient $\dfrac{d-b}{a-c}$ redonne bien $U_x$.

:::

```python run
def resoudre(a, b, c, d):
    if a != c:
        return "unique : x = " + str((d - b) / (a - c))
    if b != d:
        return "impossible : 0 = " + str(d - b)
    return "tout nombre x convient"
print(resoudre(5, 3, 2, 12))
print(resoudre(2, 1, 2, 5))
print(resoudre(2, 1, 2, 1))
for x in (0, 7, -3):
    print("vérif : 2 *", x, "+ 1 =", 2 * x + 1)
```

# Ce qu'il faut retenir

- Résoudre, c'est défaire le calcul, opération par opération, dans l'ordre inverse :
  - $\boldsymbol{ax + b = c \iff x = \dfrac{c - b}{a}}$
- Une équation est une balance : toute opération se fait des deux côtés.
- Une formule s'inverse pour chacune de ses lettres :
  - $\boldsymbol{V_c = \dfrac{\pi D N}{1000}}$
  - $\boldsymbol{N = \dfrac{1000\,V_c}{\pi D}}$
  - $\boldsymbol{D = \dfrac{1000\,V_c}{\pi N}}$
- Vérifier en recalculant en avant : c'est rapide et ça ne ment pas.
- Image mentale : le film du calcul rembobiné, ou la droite lue à l'envers.
- En GMP : vitesse de coupe, fréquence de broche, ressorts, toutes les formules de dimensionnement.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Résoudre $ax + b = c$ | $x = \frac{c - b}{a}$ | Les formules, exercice 1 |
| Trouver un diamètre à $V_c$ et $N$ donnés | $D = \frac{1000\,V_c}{\pi N}$ | Exemple travaillé |
| Trouver $N$ à $V_c$ imposée | $N = \frac{1000\,V_c}{\pi D}$ | Exercice 3 |
| Remonter une chaîne de formules | inverser étage par étage, en commençant par le dernier | Exercice 2 |
| Vérifier une résolution | recalculer en avant | Exemple travaillé |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser une expression littérale](https://youtu.be/FOSVfFdDi7w)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Réduire une expression](https://youtu.be/qEUb4IU-HiY)
- [YouTube — équations du premier degré, 3ème, cours et exemples](https://www.youtube.com/results?search_query=%C3%A9quations+premier+degr%C3%A9+3%C3%A8me+cours)
- [YouTube — vitesse de coupe et fréquence de rotation](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+usinage)
- [Mathovore — Équations](https://mathovore.fr/les-equations-et-inequations-cours-maths-26)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [éduscol — enseigner au cycle 4 (programme de mathématiques)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
