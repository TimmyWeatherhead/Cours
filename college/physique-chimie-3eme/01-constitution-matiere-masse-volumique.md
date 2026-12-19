---
id: Timmy-PHY-3EM-MAT-001
titre: De l'atome à la pièce : matière, masse et masse volumique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, matière, atome, molécule, masse, volume, masse volumique]
ordre: 1
resume: Toute la matière est faite d'atomes et de molécules. On mesure sa quantité de matière par sa masse (kg) et l'espace qu'elle occupe par son volume (m³) ; la masse volumique ρ = m/V caractérise chaque matériau (acier 7850 kg/m³, eau 1000 kg/m³). À l'atelier, elle dit si une pièce flotte ou coule, et elle sert à calculer la masse d'une pièce à partir de son volume.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Point de départ du fil en physique** · **Vient de** : [puissances, préfixes et SI](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) (fil 2, maths) · **Sert à** : [changements d'état et pression](07-changements-etat-pression.md), [mélanges et solutions](08-melanges-solutions-concentration.md), [transformations chimiques](09-transformations-chimiques-bilan.md) → masse volumique des matériaux en [technologie](../technologie-3eme/05-materiaux-essais.md)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et transformations de la matière : constitution de la matière (atomes, molécules), masse, volume, masse volumique

# Ce que la notion représente

## Toute la matière est faite de particules invisibles

Un carton de la cellule de palettisation pèse $12\,kg$ : pourtant, à l'œil nu, on ne voit que de la matière **continue**. En zoomant, la matière est faite de **molécules**, elles-mêmes faites d'**atomes** (comme des briques invisibles). Un atome mesure environ $10^{-10}\,m$ : un millimètre contient environ dix millions d'atomes rangés.

::: facile
La matière est faite de **molécules**.
Une molécule est faite d'**atomes**.
Un atome mesure environ 0,0000000001 m (10⁻¹⁰ m).
:::

## La masse mesure la quantité de matière

La **masse** $m$ mesure la quantité de matière d'un objet. Elle se mesure en **kilogramme (kg)**, unité de base du SI. Elle ne dépend pas du lieu : un carton de $12\,kg$ sur Terre ou sur la Lune garde la même masse. On la mesure avec une **balance**.

::: facile
La **masse** se mesure en **kilogramme (kg)**.
On la mesure avec une **balance**.
La masse ne change pas quand on change de planète.
:::

## Le volume mesure l'espace occupé

Le **volume** $V$ mesure l'espace occupé par un objet. Unité SI : le **mètre cube (m³)**. Unités usuelles : le litre (L), avec $1\,L = 1\,dm^3 = 10^{-3}\,m^3$, et le centimètre cube (cm³), avec $1\,cm^3 = 1\,mL = 10^{-6}\,m^3$. On mesure un volume de liquide avec une **éprouvette graduée** ; le volume d'un parallélépipède rectangle se calcule : $V = L \times l \times h$.

![1. Une éprouvette graduée de 0 à 100 mL, avec le ménisque lu au trait 40 mL. 2. Un parallélépipède de L = 10 cm, l = 5 cm, h = 4 cm : V = 200 cm³ = 0,2 L](img/matiere-volumes.svg)

## La masse volumique caractérise un matériau

Deux objets de même volume n'ont pas la même masse : $1\,L$ d'eau a une masse de $1\,kg$, mais $1\,L$ d'acier a une masse d'environ $7,85\,kg$. La **masse volumique** $\rho$ (rho) d'un matériau est la masse d'un mètre cube de ce matériau :

$$\rho = \frac{m}{V}$$

Elle s'exprime en kg/m³ (SI) ou, souvent, en g/cm³ : $1\,g/cm^3 = 1000\,kg/m^3$. Quelques valeurs usuelles : eau $\rho = 1000\,kg/m^3 = 1\,g/cm^3$ ; acier $\rho = 7850\,kg/m^3 = 7,85\,g/cm^3$ ; aluminium $\rho = 2700\,kg/m^3$ ; air $\rho \approx 1,2\,kg/m^3$.

**Ce que cela représente.** La masse volumique dit **à quel point la matière est « tassée »**. Si $\rho_{objet} < \rho_{liquide}$, l'objet **flotte** ; sinon il **coule**. L'huile ($\rho \approx 920\,kg/m^3$) flotte sur l'eau.

::: facile
La **masse volumique** ρ = m / V caractérise un matériau.
Unité : le kg/m³. 1 g/cm³ = 1000 kg/m³.
Eau : 1000 kg/m³. Acier : 7850 kg/m³.
Un objet flotte si sa masse volumique est plus petite que celle du liquide.
:::

```mermaid
flowchart TB
    A["Matière<br/>atomes, molécules"] --> B["Masse m (kg)<br/>quantité de matière"]
    A --> C["Volume V (m³)<br/>espace occupé"]
    B --> D["Masse volumique<br/>ρ = m / V (kg/m³)"]
    C --> D
    D --> E["Caractérise le matériau<br/>flotte ou coule"]
```

> **À retenir** : la masse volumique $\rho = m/V$ est une **propriété du matériau**, pas de l'objet : un petit morceau d'acier et une grosse poutre en acier ont la même masse volumique, $7850\,kg/m^3$.

# Les formules

## Masse volumique et conversions

$$\rho = \frac{m}{V} \qquad m = \rho \times V \qquad V = \frac{m}{\rho}$$

**Ce que cela représente.**

- **Données.** Une pièce parallélépipédique en acier, de dimensions $L = 10\,cm$, $l = 5\,cm$, $h = 4\,cm$ ; $\rho_{acier} = 7,85\,g/cm^3$.
- **Méthode.** On calcule d'abord le volume en cm³, puis la masse en g avec la masse volumique en g/cm³ — **les unités doivent correspondre** (sinon on convertit avant, voir le regard SI).
- **Résultat.**

  $$V = 10 \times 5 \times 4 = 200\,cm^3 \qquad m = 7{,}85 \times 200 = 1570\,g = 1{,}57\,kg$$

- **Interprétation.** Une pièce de 200 cm³ en acier pèse environ 1,57 kg : c'est lourd pour sa taille, parce que l'acier est dense.

![1. La pièce de 10 × 5 × 4 cm avec son volume V = 200 cm³. 2. La formule ρ = m/V : avec ρ = 7,85 g/cm³, la masse vaut m = 1570 g = 1,57 kg](img/matiere-piece-acier.svg)

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $m$ | masse | kg | carton de 12 kg |
| $V$ | volume | m³ | réservoir de 0,05 m³ |
| $\rho$ | masse volumique | kg/m³ | acier 7850 kg/m³ |

## Le regard du Système international

Le SI compte **7 unités de base** (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : mètre (m), kilogramme (kg), seconde (s), ampère (A), kelvin (K), mole (mol), candela (cd). Le kilogramme est la seule unité de base avec un préfixe (k = 10³) : 1 kg = 1000 g.

**Conversions avant le calcul** (jamais après) :

- $1\,m^3 = 10^6\,cm^3 = 10^3\,L$ ; donc $1\,cm^3 = 10^{-6}\,m^3$ et $1\,L = 10^{-3}\,m^3$.
- $1\,kg/m^3 = \dfrac{10^{-3}\,kg}{10^{-6}\,m^3} \cdot 10^{-3} = 10^{-3}\,\dfrac{kg}{m^3}\cdot 10^{6}\,\dfrac{cm^3}{m^3}$… plus simplement : $\rho$ en g/cm³ × 1000 = $\rho$ en kg/m³. Exemple : $\rho_{acier} = 7{,}85\,g/cm^3 = 7850\,kg/m^3$ ✓.

**Tableau d'homogénéité.**

| Formule | Vérification d'homogénéité |
|---|---|
| $\rho = \dfrac{m}{V}$ | $\dfrac{kg}{m^3} = kg·m^{-3}$ ✓ (unité SI de masse volumique) |
| $V = L \times l \times h$ | $m \times m \times m = m^3$ ✓ |
| $m = \rho \times V$ | $(kg·m^{-3}) \times m^3 = kg$ ✓ |

**Règle.** On ne mélange jamais des grandeurs de nature différente, et on convertit **avant** de calculer : avec $V = 200\,cm^3$ et $\rho = 7850\,kg/m^3$, on convertit d'abord $V = 200\,cm^3 = 2\times 10^{-4}\,m^3$, puis $m = 7850 \times 2\times 10^{-4} = 1{,}57\,kg$ ✓.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P1["Puissances et préfixes<br/>(maths, fil 2)"] --> N["Masse volumique<br/>ρ = m / V"]
    N --> E1["Changements d'état,<br/>pression (ch. 7)"]
    N --> E2["Mélanges, solutions<br/>(ch. 8)"]
    N --> E3["Masse conservée dans<br/>une réaction (ch. 9)"]
    N --> E4["Essais de matériaux<br/>(technologie 3e, ch. 5)"]
```

Le fil 2 des maths a donné les [puissances de 10 et les préfixes du SI](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) : ils servent ici à écrire $10^{-10}\,m$ pour un atome et à convertir $g/cm^3 \leftrightarrow kg/m^3$. La masse volumique est la **première grandeur intensive** du fil : elle caractérise le matériau, pas l'objet, et elle servira dans tous les chapitres suivants (flottaison, pression, concentration, réactions).

# Exemple travaillé

**Quelle masse d'aluminium pour la même pièce ?** La pièce de l'exemple ($10 \times 5 \times 4\,cm$) existe aussi en aluminium, de masse volumique $\rho = 2700\,kg/m^3 = 2{,}7\,g/cm^3$. Quelle est sa masse ?

**Étape 1, le volume.** Il ne change pas, c'est la même pièce :

$$V = 10 \times 5 \times 4 = 200\,cm^3$$

**Étape 2, convertir la masse volumique.** On travaille en g et cm³ : $\rho = 2{,}7\,g/cm^3$ (déjà dans les bonnes unités).

**Étape 3, calculer la masse.**

$$m = \rho \times V = 2{,}7 \times 200 = 540\,g = 0{,}54\,kg$$

**Étape 4, vérifier.** En unités SI : $V = 2\times 10^{-4}\,m^3$ et $m = 2700 \times 2\times 10^{-4} = 0{,}54\,kg$ ✓.

```python run
rho_acier, rho_alu, V_cm3 = 7.85, 2.7, 200
m_acier = rho_acier * V_cm3
m_alu = rho_alu * V_cm3
print(f"acier : m = {m_acier:.0f} g = {m_acier/1000:.2f} kg")
print(f"aluminium : m = {m_alu:.0f} g = {m_alu/1000:.2f} kg")
print(f"rapport acier/alu = {m_acier/m_alu:.2f} (attendu 7850/2700 = {7850/2700:.2f})")
```

![Deux barres de même volume 200 cm³ : acier 1570 g, aluminium 540 g — l'acier est environ 2,9 fois plus lourd](img/matiere-comparaison.svg)

**Sur le graphe.** Les deux barres ont la même longueur (même volume), mais la barre acier est presque trois fois plus haute (masse) : le rapport des masses vaut $\frac{1570}{540} \approx 2{,}91 = \frac{7850}{2700}$ — c'est exactement le rapport des masses volumiques, puisque $m = \rho V$ à $V$ fixé.

**Étape 5, interpréter.** Pour la même pièce, l'aluminium fait gagner environ 1 kg : c'est pourquoi les bâtis de machines légères sont en aluminium, et les outils de coupe en acier (dureté).

# Pièges classiques

> **Piège 1** : confondre masse et poids. La masse (kg) est la quantité de matière ; le poids (N) est la force de gravitation, calculé au [chapitre 3](03-forces-poids-equilibre.md) avec $P = m\,g$. Sur la Lune, la masse reste 12 kg, le poids tombe à environ 19,6 N **Détection :** une « masse » exprimée en newtons est un poids.

> **Piège 2** : calculer avec des unités mélangées. Avec $\rho = 7850\,kg/m^3$ et $V = 200\,cm^3$, écrire $m = 7850 \times 200 = 1\,570\,000$ est faux de 6 ordres de grandeur : il faut d'abord $V = 2\times 10^{-4}\,m^3$ **Détection :** écrire les unités à chaque ligne et vérifier l'homogénéité avant de poser le calcul.

> **Piège 3** : croire que la masse volumique dépend de la taille. Couper la pièce en deux divise $m$ et $V$ par 2, mais $\rho = \frac{m/2}{V/2} = \rho$ ne change pas **Détection :** la masse volumique est la même pour tous les échantillons d'un même matériau.

> **Piège 4** : lire un ménisque au mauvais endroit. On lit le **bas** du ménisque (courbure du liquide) à hauteur d'œil, pas le haut : sur une éprouvette, lire 41 mL au lieu de 40 mL fausse la masse volumique de 2,5 % **Détection :** œil au niveau du trait à lire.

> **Piège 5** : confondre volume de l'objet et volume déplacé. Un objet plongé déplace un volume de liquide **égal à son propre volume** (s'il est complètement immergé) : c'est la méthode de déplacement d'eau pour mesurer $V$ **Détection :** le niveau monte exactement du volume de l'objet.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Conversions d'unités de volume (×1)

Convertir : 1. $3\,L$ en m³ ; 2. $250\,cm^3$ en L ; 3. $5\,mL$ en m³.

**Solution**

1. $3\,L = 3 \times 10^{-3}\,m^3 = 0{,}003\,m^3$.
2. $250\,cm^3 = 250 \times 10^{-6}\,m^3 = 2{,}5\times 10^{-4}\,m^3 = 0{,}25\,L$ ✓ (car $1\,cm^3 = 1\,mL$).
3. $5\,mL = 5\,cm^3 = 5\times 10^{-6}\,m^3$.

Vérification : $1\,m^3 = 1000\,L$, donc $0{,}003\,m^3 \times 1000 = 3\,L$ ✓.

::: demonstration

**Données.** Les équivalences $1\,m^3 = 10^6\,cm^3$ et $1\,L = 10^3\,cm^3$.

**On cherche.** Le facteur de conversion entre L et m³.

**Raisonnement.** On écrit $1\,m^3 = 10^6\,cm^3$ et $1\,L = 10^3\,cm^3$, donc $1\,m^3 = 10^6\,cm^3 = 10^6 \times \frac{1}{10^3}\,L = 10^3\,L$. Ainsi :

$$1\,L = 10^{-3}\,m^3 \qquad 1\,m^3 = 10^3\,L$$

**Conclusion.** Pour passer de L à m³, on multiplie par $10^{-3}$ ; pour passer de cm³ à m³, par $10^{-6}$. **Analyse d'unités** : $cm^3 = (10^{-2}\,m)^3 = 10^{-6}\,m^3$ ✓.

:::

```python run
print("3 L =", 3e-3, "m³")
print("250 cm³ =", 250e-6, "m³ =", 250e-6 * 1000, "L")
print("5 mL =", 5e-6, "m³")
```

## Exercice 2 — Masse d'un carton de palettisation (×2)

Un carton vide a un volume de $0{,}06\,m^3$ et une masse volumique de $800\,kg/m^3$ (carton ondulé). Calculer sa masse en kg, puis en g.

**Solution.** On applique $m = \rho \times V$ en unités SI :

$$m = 800 \times 0{,}06 = 48\,kg$$

Vérification en g/cm³ : $\rho = 0{,}8\,g/cm^3$ et $V = 0{,}06\,m^3 = 6\times 10^4\,cm^3$, donc $m = 0{,}8 \times 6\times 10^4 = 4{,}8\times 10^4\,g = 48\,kg$ ✓.

::: demonstration

**Données.** $\rho$ en kg/m³ et $V$ en m³.

**On cherche.** $m$.

**Raisonnement.** Par définition de la masse volumique, $\rho = \frac{m}{V}$, donc en multipliant les deux membres par $V$ :

$$m = \rho \times V$$

**Conclusion.** $m = \rho\,V$, homogène : $(kg·m^{-3}) \times m^3 = kg$ ✓.

:::

```python run
rho, V = 800, 0.06
m = rho * V
print(f"m = {rho} × {V} = {m} kg = {m*1000:.0f} g")
```

## Exercice 3 — Flottaison de l'huile sur l'eau (×3)

On verse $100\,mL$ d'huile ($\rho = 920\,kg/m^3$) dans un verre contenant $200\,mL$ d'eau ($\rho = 1000\,kg/m^3$).

1. Calculer la masse d'huile et la masse d'eau.
2. L'huile flotte-t-elle sur l'eau ? Justifier avec les masses volumiques.

**Solution.**

1. Volumes en m³ : $V_{huile} = 100\,mL = 10^{-4}\,m^3$ ; $V_{eau} = 2\times 10^{-4}\,m^3$.

   $$m_{huile} = 920 \times 10^{-4} = 0{,}092\,kg = 92\,g$$

   $$m_{eau} = 1000 \times 2\times 10^{-4} = 0{,}2\,kg = 200\,g$$

2. $920 < 1000$ : la masse volumique de l'huile est inférieure à celle de l'eau, donc **l'huile flotte sur l'eau**.

::: demonstration

**Données.** Deux liquides non miscibles de masses volumiques $\rho_1$ et $\rho_2$.

**On cherche.** Lequel flotte.

**Raisonnement.** Un objet (ou un liquide) flotte dans un liquide si sa masse volumique est inférieure à celle du liquide : $\rho_1 < \rho_2 \Rightarrow$ le liquide 1 flotte sur le liquide 2. En effet, à volume égal $V$, les masses sont $m_1 = \rho_1 V$ et $m_2 = \rho_2 V$ ; si $\rho_1 < \rho_2$, la poussée d'Archimède (égale au poids du liquide déplacé, $m_2 g$) dépasse le poids de l'objet ($m_1 g$).

**Conclusion.** Le liquide de plus petite masse volumique flotte. **Analyse d'unités** : la comparaison $\rho_1 < \rho_2$ n'a de sens que dans la même unité (kg/m³ ici) ✓.

:::

```python run
m_h = 920 * 1e-4
m_e = 1000 * 2e-4
print(f"huile : {m_h*1000:.0f} g ; eau : {m_e*1000:.0f} g")
print("920 < 1000 -> l'huile flotte sur l'eau")
```

![Deux colonnes de même hauteur : huile (ρ = 920 kg/m³) au-dessus, eau (ρ = 1000 kg/m³) en dessous, avec les masses 92 g et 200 g pour 100 mL et 200 mL](img/matiere-flottaison.svg)

**Sur le graphe.** À volume égal, la barre « eau » est plus haute que la barre « huile » : la masse volumique de l'eau est plus grande, donc l'huile reste au-dessus.

## Exercice 4 — Volume d'une palette de cartons (×4, exercice pivot : logistique)

La cellule de palettisation empile des cartons de $12\,kg$ sur une palette. Chaque carton a une masse volumique $\rho = 800\,kg/m^3$. Le [projet technique](../technologie-3eme/10-projet-technique-cdcf-maquettage.md) demande le volume total de 12 cartons de masse $12\,kg$ chacun, puis la masse totale.

1. Calculer le volume d'un carton.
2. En déduire le volume total des 12 cartons.
3. Vérifier la masse totale.

**Solution.**

1. On inverse $\rho = \frac{m}{V}$ :

   $$V_{carton} = \frac{m}{\rho} = \frac{12}{800} = 0{,}015\,m^3 = 15\,L$$

2. Volume total :

   $$V_{tot} = 12 \times 0{,}015 = 0{,}18\,m^3$$

3. Masse totale : $M = 12 \times 12 = 144\,kg$. Vérification : $M = \rho \times V_{tot} = 800 \times 0{,}18 = 144\,kg$ ✓.

::: demonstration

**Données.** $m$ la masse d'un carton, $\rho$ la masse volumique, $n$ le nombre de cartons.

**On cherche.** Le volume total $V_{tot}$.

**Raisonnement.** Chaque carton a pour volume $V = \frac{m}{\rho}$ (on inverse la définition). Le volume total est la somme des volumes (les volumes s'ajoutent) :

$$V_{tot} = n \times V = \frac{n\,m}{\rho}$$

**Conclusion.** $V_{tot} = \dfrac{n\,m}{\rho}$ ; la masse totale vaut $M = n\,m = \rho\,V_{tot}$, cohérent. **Analyse d'unités** : $\dfrac{kg}{kg·m^{-3}} = m^3$ ✓.

:::

```python run
m, rho, n = 12, 800, 12
V = m / rho
print(f"V d'un carton = {m}/{rho} = {V} m³ = {V*1000:.0f} L")
print(f"V total = {n} × {V} = {n*V} m³ ; M = {n*m} kg")
print(f"vérification : rho × Vtot = {rho * n * V} kg")
```

![1. Un carton de 12 kg et volume 15 L. 2. Une palette de 12 cartons : volume total 0,18 m³, masse totale 144 kg](img/matiere-palette.svg)

**Sur le graphe.** Le panneau 2 additionne 12 fois le volume du panneau 1 : $12 \times 15\,L = 180\,L = 0{,}18\,m^3$, et la masse totale $12 \times 12\,kg = 144\,kg$ se lit en haut de la palette.

## Exercice 5 — Masse volumique en lettres (×5, synthèse)

On a deux objets A et B de même masse $m$. L'objet A a un volume $V_A$ et l'objet B un volume $V_B = 2\,V_A$.

1. Exprimer $\rho_A$ et $\rho_B$ en fonction de $m$, $V_A$, $V_B$.
2. Montrer que $\rho_B = \dfrac{\rho_A}{2}$.
3. Application : A est en acier ($\rho_A = 7850\,kg/m^3$), B est en aluminium. Calculer $\rho_B$ et dire si c'est cohérent avec l'aluminium ($2700\,kg/m^3$) — que faudrait-il pour que ce soit exact ?

**Solution.**

1. Par définition : $\rho_A = \dfrac{m}{V_A}$ et $\rho_B = \dfrac{m}{V_B}$.
2. Comme $V_B = 2\,V_A$ :

   $$\rho_B = \frac{m}{2\,V_A} = \frac{1}{2} \times \frac{m}{V_A} = \frac{\rho_A}{2}$$

3. $\rho_B = \dfrac{7850}{2} = 3925\,kg/m^3$. Ce n'est pas 2700 kg/m³ : l'égalité $V_B = 2 V_A$ à masse égale donnerait un matériau de masse volumique 3925 kg/m³, entre l'aluminium et l'acier (par exemple un alliage). Pour que B soit de l'aluminium pur à masse égale, il faudrait $V_B = \frac{\rho_A}{\rho_B}\,V_A = \frac{7850}{2700}\,V_A \approx 2{,}91\,V_A$.

::: demonstration

**Théorème.** Deux objets de même masse $m$ et de volumes $V_A$ et $V_B$ ont pour masses volumiques $\rho_A = \frac{m}{V_A}$, $\rho_B = \frac{m}{V_B}$, et :

$$\frac{\rho_B}{\rho_A} = \frac{V_A}{V_B}$$

**Démonstration.** On part des définitions :

$$\rho_B = \frac{m}{V_B} = \frac{m}{V_B} \times \frac{V_A}{V_A} \times \frac{\rho_A V_A}{m} = \rho_A \times \frac{V_A}{V_B}$$

car $m = \rho_A V_A$. Donc $\rho_B = \rho_A \times \frac{V_A}{V_B}$, et si $V_B = 2V_A$, $\rho_B = \frac{\rho_A}{2}$. **Interprétation** : à masse égale, le volume et la masse volumique varient en sens inverse. **Analyse d'unités** : $\frac{V_A}{V_B}$ est sans unité, donc $\rho_B$ a bien l'unité de $\rho_A$ ✓.

:::

```python run
rho_A, VA = 7850, 1.0
rho_B = rho_A / 2
print(f"si V_B = 2 V_A : rho_B = {rho_A}/2 = {rho_B} kg/m³")
print(f"pour de l'aluminium pur : V_B = {7850/2700:.2f} × V_A")
```

# Ce qu'il faut retenir

- La matière est faite d'**atomes** et de **molécules** (taille ≈ $10^{-10}\,m$).
- La **masse** $m$ (kg) mesure la quantité de matière ; le **volume** $V$ (m³) l'espace occupé.
- La **masse volumique** caractérise un matériau :
  - $\boldsymbol{\rho = \dfrac{m}{V}}$ (kg/m³), aussi $\boldsymbol{m = \rho V}$, $\boldsymbol{V = \dfrac{m}{\rho}}$
- Valeurs usuelles : eau $1000\,kg/m^3$, acier $7850\,kg/m^3$, aluminium $2700\,kg/m^3$, air ≈ $1{,}2\,kg/m^3$.
- Conversions : $1\,L = 10^{-3}\,m^3$, $1\,cm^3 = 10^{-6}\,m^3$, $1\,g/cm^3 = 1000\,kg/m^3$.
- Un objet flotte si sa masse volumique est inférieure à celle du liquide.
- Image mentale : la matière « tassée » — plus ρ est grand, plus c'est lourd à volume égal.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une masse volumique | $\rho = \frac{m}{V}$ | Les formules |
| Trouver la masse d'une pièce | $m = \rho \times V$ (unités correspondantes !) | Exemple travaillé |
| Trouver le volume d'un objet | $V = \frac{m}{\rho}$ ou $V = L \times l \times h$ | Exercice 4 |
| Convertir L ↔ m³, cm³ ↔ m³ | × 10⁻³, × 10⁻⁶ | Exercice 1 |
| Savoir si un objet flotte | comparer $\rho_{objet}$ et $\rho_{liquide}$ | Exercice 3 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [BIPM — préfixes du SI](https://www.bipm.org/fr/measurement-units/si-prefixes)
- [YouTube — masse volumique, cours et exercices 3e](https://www.youtube.com/results?search_query=masse+volumique+3%C3%A8me+cours+exercices)
- [YouTube — la constitution de la matière, atomes et molécules](https://www.youtube.com/results?search_query=constitution+mati%C3%A8re+atome+mol%C3%A9cule+3%C3%A8me)
- [Matériaux et essais mécaniques (technologie 3e)](../technologie-3eme/05-materiaux-essais.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
